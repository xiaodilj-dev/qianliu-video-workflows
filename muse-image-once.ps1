# Muse Image single-shot helper for Windows PowerShell 5.1 and PowerShell 7.
# No modules. No network without -Send. -Receipt works entirely offline.
[CmdletBinding(DefaultParameterSetName='Preview')]
param(
    [Parameter(Mandatory,ParameterSetName='Send')][switch]$Send,
    [Parameter(Mandatory,ParameterSetName='Receipt')][string]$Receipt,
    [Parameter(ParameterSetName='Send')][string]$Prompt = 'Vertical product storyboard still: blue carton with a white paper band on a gray table.',
    [string]$OutputDirectory = '.'
)
$ErrorActionPreference = 'Stop'
if ($PSCmdlet.ParameterSetName -eq 'Preview' -or ($PSCmdlet.ParameterSetName -eq 'Send' -and !$Send)) {
    Write-Output 'No network request. To make one billable request, use -Send with a Special-Muse-1 token. To extract a saved response without a request, use -Receipt FILE.json.'
    return
}
$outDir = (Get-Item -LiteralPath $OutputDirectory).FullName
if (-not [IO.Directory]::Exists($outDir)) { throw 'OutputDirectory must be an existing folder.' }
$stem = Join-Path $outDir ('muse-' + (Get-Date -Format 'yyyyMMdd-HHmmss') + '-' + [Guid]::NewGuid().ToString('N').Substring(0,10))
function Write-NewFile([string]$FilePath,[byte[]]$Bytes) {
    $f = [IO.File]::Open($FilePath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
    try { $f.Write($Bytes,0,$Bytes.Length) } finally { $f.Dispose() }
}

if ($PSCmdlet.ParameterSetName -eq 'Send') {
    if ([string]::IsNullOrWhiteSpace($Prompt)) { throw 'A non-empty prompt is required.' }
    $uri = 'https://www.plusapi.cn/v1/images/generations'
    Add-Type -AssemblyName System.Net.Http
    $h = [Net.Http.HttpClientHandler]::new()
    $h.AllowAutoRedirect = $false
    $client = [Net.Http.HttpClient]::new($h)
    $client.Timeout = [TimeSpan]::FromSeconds(180)
    $client.MaxResponseContentBufferSize = 32MB
    $req = [Net.Http.HttpRequestMessage]::new([Net.Http.HttpMethod]::Post,$uri)
    $req.Headers.ExpectContinue = $false
    $resp = $null
    $token = $null
    try {
        $json = [ordered]@{model='muse-image';prompt=$Prompt;size='1024x1536';n=1} | ConvertTo-Json -Compress
        $req.Content = [Net.Http.StringContent]::new($json,[Text.Encoding]::UTF8,'application/json')
        Write-Output 'One billable POST, no script retry. If an earlier attempt timed out, check usage first.'
        $token = Read-Host 'Enter a dedicated Special-Muse-1 token (hidden)' -AsSecureString
        if (!$token -or $token.Length -eq 0) { throw 'No token entered. No request sent.' }
        $req.Headers.Authorization = [Net.Http.Headers.AuthenticationHeaderValue]::new('Bearer',[Net.NetworkCredential]::new('',$token).Password)
        try {
            $resp = $client.SendAsync($req).GetAwaiter().GetResult()
            $code = [int]$resp.StatusCode
            Write-Output ("HTTP " + $code)
            if (-not $resp.IsSuccessStatusCode) { throw 'Response was not a success.' }
            $raw = $resp.Content.ReadAsByteArrayAsync().GetAwaiter().GetResult()
        } catch {
            throw 'No successful image response. Check the original call in /console/log before deciding whether to submit another. The script did not retry.'
        }
        $saved = "$stem.json"
        Write-NewFile $saved $raw
        Write-Output ("Saved original response: " + $saved)
    } finally {
        if ($null -ne $resp) { $resp.Dispose() }
        $req.Dispose()
        $client.Dispose()
        if ($null -ne $token) { $token.Dispose() }
    }
} else {
    $saved = (Get-Item -LiteralPath $Receipt).FullName
    if (-not [IO.File]::Exists($saved) -or (Get-Item -LiteralPath $saved).Length -gt 32MB) { throw 'Please choose a response JSON file no larger than 32 MiB.' }
}
$obj = [IO.File]::ReadAllText($saved,[Text.Encoding]::UTF8) | ConvertFrom-Json
$encoded = @($obj.data)[0].b64_json
if ([string]::IsNullOrWhiteSpace($encoded)) { throw 'Missing data[0].b64_json. Keep the JSON and check the original usage record.' }
try { [byte[]]$pic = [Convert]::FromBase64String($encoded) } catch { throw 'Invalid image encoding. Keep the original JSON.' }
if ($pic.Length -lt 12) { throw 'Image data too short. Keep the original JSON.' }
$magic = [BitConverter]::ToString($pic,0,12)
if ($magic.StartsWith('89-50-4E-47-0D-0A-1A-0A-')) { $ext = 'png' }
elseif ($magic.StartsWith('FF-D8-FF-')) { $ext = 'jpg' }
elseif ($magic -like '52-49-46-46-??-??-??-??-57-45-42-50') { $ext = 'webp' }
else { throw 'Unrecognized image format. Keep the original JSON. No image was written.' }
$dest = "$stem.$ext"
Write-NewFile $dest $pic
Write-Output ("Saved image: " + $dest)
