# Shot Budget & Receipts for Dify

Plan Muse video shots with Qianliu's current public group price, submit a single approved text-to-video request, and retrieve the result by its job ID. Qianliu is an independent third-party gateway. This is a community tool built by its operator. It has no affiliation with Dify or Meta.

## Install and try a quote

Import the package from **Plugins → Install Plugin → Local Package File** if local installation is enabled in your Dify deployment. Use the estimate tool in a workflow. A quote calls only the public price endpoint and requires no model balance. If prompted to configure credentials for quoting, leave the optional token empty.

For example, enter 4 requested seconds, 5 planned submissions and 4 expected accepted shots. The output separates requested seconds, the documented delivery duration tier, estimated total credits and estimated cost per accepted shot. At the sample rate of 0.038233 USD-denominated credits per requested second on 4 December 2026, the estimates are 0.152932 per attempt and 0.191165 per accepted shot. Rates can change. The tool reads the public price each time and stops if it cannot verify the expected per-second route.

For an editor planning four 4-second shots, the timeline needs 16 seconds. The documented 5-second delivery tier leaves an estimated 1 second to trim per accepted take. With five submissions, the five-shot estimate divided by those 16 seconds gives 0.047791 credits per planned edit second at the example rate. Confirm actual duration and quality in the media file before cutting.

The plugin is free. Its only runtime network destination is `https://www.plusapi.cn` on port 443. It uses a fixed endpoint for each operation and does not follow redirects, download media, or accept callbacks. Your deployment must allow outbound HTTPS to this host. An existing account balance is only needed to submit a paid job.

## One paid shot

Create a dedicated token in the **Special-Muse-Video-1** group restricted to **muse-video**. Set an account-side expiry and quota suitable for the test. Configure the token as the plugin's secret credential. Never paste it in a prompt.

1. Add **Submit one approved shot** to a manually controlled workflow. Set a maximum public estimate, such as 0.16 credit for the example above. Enable the paid step only when you approve the call. Supply seconds (4–30), frame size and a shot description you may share.
2. Disable automatic retries on this node. Each execution with approval enabled can create a separate billable job. A second workflow execution is a separate submission. The public estimate guard checks one call and cannot enforce cumulative spend or account-specific final charges.
3. Save the job ID. Run **Check an existing job** with the same token. Allow 10–20 seconds between checks. A completed job may return a private media link. Download authorized output promptly. An unconfirmed submission requires checking the original time in the console; do not restart solely because an HTTP response was lost.

Users can inspect [the original operator-funded clip and billing evidence](https://www.plusapi.cn/news/focus/458) without signing up. The sample request is independent of marketplace usage or customer spend. The [price card](https://www.plusapi.cn/pricing?keyword=muse) and [gateway documentation](https://docs.plusapi.cn/reference/v1/videos?leaf=c%3A1793756879519) describe the route. The plugin does not support reference-image URLs or arbitrary upstream endpoints.

[Source repository](https://github.com/xiaodilj-dev/qianliu-video-workflows). Operator contact: 2581198389@qq.com. See [privacy and data flow](PRIVACY.md).
