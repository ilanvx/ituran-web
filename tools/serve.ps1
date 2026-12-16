# Small local web server for the Ituran site (no installation needed).
# Serves the site folder on http://localhost:<port>/ and opens the home page in the default browser.
$ErrorActionPreference = 'Stop'
$root = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$types = @{
  '.html'='text/html; charset=utf-8'; '.htm'='text/html; charset=utf-8'; '.css'='text/css; charset=utf-8';
  '.js'='text/javascript; charset=utf-8'; '.json'='application/json; charset=utf-8'; '.svg'='image/svg+xml';
  '.png'='image/png'; '.jpg'='image/jpeg'; '.jpeg'='image/jpeg'; '.gif'='image/gif'; '.webp'='image/webp';
  '.ico'='image/x-icon'; '.mp4'='video/mp4'; '.mp3'='audio/mpeg'; '.pdf'='application/pdf'; '.woff2'='font/woff2'; '.txt'='text/plain; charset=utf-8'
}

$port = 8080
while ($true) {
  $listener = New-Object System.Net.HttpListener
  $listener.Prefixes.Add("http://localhost:$port/")
  try { $listener.Start(); break } catch { $port++; if ($port -gt 8120) { throw 'No free port between 8080 and 8120' } }
}

$url = "http://localhost:$port/index.html"
Write-Host ''
Write-Host "  Ituran site is running at $url"
Write-Host '  Keep this window open while browsing. Close it (or press Ctrl+C) to stop.'
Write-Host ''
Start-Process $url

while ($listener.IsListening) {
  try { $ctx = $listener.GetContext() } catch { break }
  $res = $ctx.Response
  try {
    $rel = [Uri]::UnescapeDataString($ctx.Request.Url.AbsolutePath).TrimStart('/')
    if ($rel -eq '' -or $rel.EndsWith('/')) { $rel = $rel + 'index.html' }
    $full = [IO.Path]::GetFullPath((Join-Path $root $rel))
    if ($full.StartsWith($root, [StringComparison]::OrdinalIgnoreCase) -and (Test-Path -LiteralPath $full -PathType Leaf)) {
      $bytes = [IO.File]::ReadAllBytes($full)
      $ext = [IO.Path]::GetExtension($full).ToLower()
      if ($types.ContainsKey($ext)) { $res.ContentType = $types[$ext] } else { $res.ContentType = 'application/octet-stream' }
      $res.StatusCode = 200
    } else {
      $bytes = [Text.Encoding]::UTF8.GetBytes('404 - not found')
      $res.ContentType = 'text/plain; charset=utf-8'
      $res.StatusCode = 404
    }
    $res.ContentLength64 = $bytes.Length
    $res.OutputStream.Write($bytes, 0, $bytes.Length)
  } catch { } finally { try { $res.Close() } catch { } }
}
