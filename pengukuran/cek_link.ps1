# Menguji beberapa link file besar dan menunjukkan mana yang bisa dipakai di jaringan ini
param(
  [string[]]$Urls = @(
    "https://speed.cloudflare.com/__down?bytes=500000000",
    "https://proof.ovh.net/files/100Mb.dat",
    "http://speedtest.tele2.net/100MB.zip",
    "http://ipv4.download.thinkbroadband.com/100MB.zip",
    "https://speed.hetzner.de/100MB.bin"
  ),
  [int]$Seconds = 6,
  [string]$UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
)

if(-not (Get-Command curl.exe -ErrorAction SilentlyContinue)){
  Write-Host "curl.exe tidak ditemukan (butuh Windows 10 versi 1803 ke atas)."
  exit
}

Write-Host "Menguji $($Urls.Count) link, masing-masing sekitar $Seconds detik..."
Write-Host ""
$best = $null; $bestSpeed = 0
foreach($u in $Urls){
  $res  = & curl.exe -L -s -o NUL -m $Seconds -A $UA -w '%{http_code} %{speed_download}' $u
  $parts = "$res".Trim().Split(' ')
  $code  = $parts[0]
  $mbps  = 0
  if($parts.Count -gt 1){
    $bps = 0.0
    [void][double]::TryParse($parts[1], [System.Globalization.NumberStyles]::Float, [System.Globalization.CultureInfo]::InvariantCulture, [ref]$bps)
    $mbps = [math]::Round($bps * 8 / 1e6, 1)
  }
  $ok = ($code -match '^20') -and ($mbps -gt 1)
  $status = if($ok){"BISA"}else{"GAGAL"}
  Write-Host ("{0,-5} kode {1,-4} {2,6} Mbps  {3}" -f $status,$code,$mbps,$u)
  if($ok -and $mbps -gt $bestSpeed){ $best = $u; $bestSpeed = $mbps }
}
Write-Host ""
if($best){
  Write-Host "Link tercepat yang bisa dipakai:"
  Write-Host "  $best"
  Write-Host ""
  Write-Host "Pakai di pengukuran (link yang SAMA untuk semua sesi):"
  Write-Host "  .\titik.ps1 -Point S1_download -Load download -Url `"$best`""
}else{
  Write-Host "Semua link gagal. Kemungkinan jaringan ini memblokir unduhan ke luar."
  Write-Host "Kirim hasil di atas ke sini, atau coba dari jaringan lain."
}
