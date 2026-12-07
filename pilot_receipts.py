"""Summarize a buyer's locally recorded trial. No HTTP calls or dependencies."""
import argparse
import json
import math
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from decimal import Decimal, localcontext, ROUND_HALF_UP
from pathlib import Path


def timestamp(value):
    if not isinstance(value, str) or not re.fullmatch(
        r"[0-9]{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,6})?(?:Z|[+-](?:[01]\d|2[0-3]):[0-5]\d)", value, re.ASCII
    ):
        raise ValueError("use an ISO timestamp with a time-zone offset")
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)


def amount(value):
    if value is None:
        return None
    if not isinstance(value, str) or not re.fullmatch(r"(?:0|[1-9]\d{0,11})(?:\.\d{1,12})?", value):
        raise ValueError("use a nonnegative decimal string for credits, or null if unknown")
    return Decimal(value)


def label(value):
    if not isinstance(value, str) or not value.strip() or len(value) > 160 or any(ord(c) < 32 for c in value):
        raise ValueError("use a nonempty, single-line alias of at most 160 characters")
    return value.strip()


def measure(rows):
    if not isinstance(rows, list) or not rows or len(rows) > 50000:
        raise ValueError("expected 1 to 50000 attempts")
    groups, seen = defaultdict(list), set()
    fields = {"attempt", "route", "status", "sent_at", "observed_at", "accepted", "debited", "refunded"}
    for i, row in enumerate(rows, 1):
        try:
            if not isinstance(row, dict) or not fields <= row.keys() <= fields | {"failed_at", "full_refund_posted_at"}:
                raise ValueError("use the eight receipt fields and only the documented optional refund timestamps")
            key, route = label(row["attempt"]), label(row["route"])
            if key in seen:
                raise ValueError("duplicate attempt alias; update the original row for later polls or refunds")
            seen.add(key)
            status, accepted = row["status"], row["accepted"]
            if status not in ("ok", "failed", "pending"):
                raise ValueError("status must be ok, failed or pending")
            if accepted is not None and (status != "ok" or type(accepted) is not bool):
                raise ValueError("only an ok result can have a true or false acceptance decision")
            start, end = timestamp(row["sent_at"]), timestamp(row["observed_at"])
            if end < start:
                raise ValueError("observation precedes submission")
            debit, refund = amount(row["debited"]), amount(row["refunded"])
            if refund is not None and debit is not None and refund > debit:
                raise ValueError("refund exceeds this attempt's debit; verify the matching ledger entries")
            failure, posted = (timestamp(row[k]) if row.get(k) is not None else None
                               for k in ("failed_at", "full_refund_posted_at"))
            if failure is not None and (status != "failed" or not start <= failure <= end):
                raise ValueError("failed_at must be the recorded terminal failure between submission and observation")
            if posted is not None and (status != "failed" or not debit or refund != debit or posted < start):
                raise ValueError("full_refund_posted_at requires a failed job and a matched full positive refund after submission")
            delay = (posted-failure).total_seconds() if posted is not None and failure is not None else None
            groups[route].append((status, accepted, start, end, debit, refund, delay))
        except (ValueError, TypeError, OverflowError) as e:
            raise ValueError(f"row {i}: {e}") from None

    def one(group, per_route=False):
        ok = sum(r[0] == "ok" for r in group)
        failed = sum(r[0] == "failed" for r in group)
        times = sorted((r[3] - r[2]).total_seconds() for r in group if r[0] == "ok")
        events = sorted((t, delta) for _, _, start, end, *_ in group if start < end
                        for t, delta in ((start, 1), (end, -1)))
        active = peak = 0
        for _, delta in events:
            active += delta
            peak = max(peak, active)
        def amount_status(r):
            if r[4] is None or r[5] is None:
                return "unknown"
            if r[4] == 0:
                return "no_debit"
            if r[5] == r[4]:
                return "full"
            return "partial" if r[5] else "unrefunded"
        paired = [r for r in group if r[4] is not None and r[5] is not None]
        failed_rows = [r for r in group if r[0] == "failed"]
        accepted = sum(r[1] is True for r in group)
        with localcontext() as ctx:
            # 50,000 amounts of up to 12 integer and 12 fractional digits.
            ctx.prec = 40
            net = sum((r[4] - r[5] for r in paired), Decimal(0))
            complete = len(paired) == len(group) == ok + failed and all(
                r[1] is not None for r in group if r[0] == "ok")
            unit_cost = format((net / accepted).quantize(Decimal("0.000000000001"),
                               rounding=ROUND_HALF_UP), "f") if per_route and accepted and complete else None
        full_refunds = [r for r in failed_rows if amount_status(r) == "full"]
        delays = sorted(r[6] for r in full_refunds if r[6] is not None and r[6] >= 0)
        def rank(values, fraction):
            return values[math.ceil(fraction*len(values))-1] if values else None
        report = {
            "attempts": len(group), "ok": ok, "failed": failed, "pending": len(group) - ok - failed,
            "terminal_success_pct": round(100*ok/(ok+failed), 2) if ok+failed else None,
            "accepted": accepted, "rejected": sum(r[1] is False for r in group),
            "unreviewed_ok": sum(r[0] == "ok" and r[1] is None for r in group),
            "ok_latency_seconds_p50": rank(times, .5), "ok_latency_seconds_p95": rank(times, .95),
            "failed_full_refund_timing": {
                "measured": len(delays), "missing_timestamp": sum(r[6] is None for r in full_refunds),
                "posted_before_failure": sum(r[6] is not None and r[6] < 0 for r in full_refunds),
                "seconds_p50": rank(delays, .5), "seconds_p95": rank(delays, .95)},
            "observed_peak_in_flight": peak,
            "failed_refunds": {k: sum(amount_status(r) == k for r in failed_rows)
                               for k in ("full","partial","unrefunded","no_debit","unknown")},
            "paired_billing_rows": len(paired), "unknown_billing_rows": len(group)-len(paired),
            "known_net_account_credits": format(net, "f") if paired else None,
        }
        if per_route:
            report["net_credits_per_accepted_result"] = unit_cost
        return report
    return {"all_routes": one([r for group in groups.values() for r in group]),
            "routes": {k: one(v, True) for k,v in sorted(groups.items())}}


def unique_fields(pairs):
    row = dict(pairs)
    if len(row) != len(pairs):
        raise ValueError("duplicate JSON field; keep one verified value per field")
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="local JSON array; see HOWTO.txt")
    args = parser.parse_args()
    try:
        if args.file.stat().st_size > 16 * 1024 * 1024:
            raise ValueError("input is larger than 16 MiB")
        rows = json.loads(args.file.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
        report = measure(rows)
    except (OSError, ValueError, RecursionError) as exc:
        parser.exit(2, f"Input error: {exc}\n")
    print(json.dumps(report, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
