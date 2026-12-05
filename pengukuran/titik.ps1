param(
  [string]$Point="P1",
  [int]$Dist=0,
  [string]$Gateway="",
  [string]$Internet="8.8.8.8",
  [string]$Adapter="Wi-Fi",
  [ValidateSet("none","download")][string]$Load="none",
  [string]$Url="https://speed.cloudflare.com/__down?bytes=500000000",
  [string]$UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
  [int]$Streams=3
)

# Gateway dicari otomatis dari adapter WiFi (bisa diisi manual dengan -Gateway)
if($Gateway -eq ""){
  $cfg = Get-NetIPConfiguration -InterfaceAlias $Adapter -ErrorAction SilentlyContinue
  if($cfg -and $cfg.IPv4DefaultGateway){ $Gateway = $cfg.IPv4DefaultGateway.NextHop }
}
if($Gateway -eq ""){
  Write-Host "Gateway tidak ditemukan. Pastikan tersambung ke WiFi, atau isi manual: -Gateway <ip>"
  exit
}
Write-Host "Gateway: $Gateway | Internet: $Internet | Beban: $Load (unduhan paralel: $Streams)"

# Cek cepat apakah kedua target membalas ping (jaringan tertentu memblokir ICMP)
$ok1 = Test-Connection $Gateway  -Count 2 -Quiet
$ok2 = Test-Connection $Internet -Count 2 -Quiet
if(-not $ok1 -or -not $ok2){
  Write-Host "PERINGATAN: balasan ping gateway = $ok1, internet = $ok2"
  if((Read-Host "Tetap lanjut? (y/n)") -ne "y"){ exit }
}

# Kalau kondisi download: pastikan curl.exe ada dan URL bisa diakses
if($Load -eq "download"){
  if(-not (Get-Command curl.exe -ErrorAction SilentlyContinue)){
    Write-Host "curl.exe tidak ditemukan (butuh Windows 10 versi 1803 ke atas)."
    exit
  }
  $code = & curl.exe -L -s -o NUL -m 4 -A $UA -w '%{http_code}' $Url
  if($code -notmatch '^20'){
    Write-Host "URL download tidak bisa diakses (kode: $code)."
    Write-Host "Jalankan .\cek_link.ps1 untuk mencari link yang bisa dipakai, lalu pakai: -Url <link>"
    exit
  }
}

Write-Host "Mulai ukur $Point. Tunggu sekitar 100 detik, jangan tutup jendela ini..."

# Dua ping jalan bersamaan di latar belakang (100 paket, timeout 1 detik supaya total sekitar 100 detik)
Start-Process ping -ArgumentList "-n","100","-w","1000",$Internet -WindowStyle Hidden
Start-Process ping -ArgumentList "-n","100","-w","1000",$Gateway  -WindowStyle Hidden

# Beban download selama 100 detik (tiap aliran mengulang unduhan kalau file selesai lebih cepat)
$jobs = @()
if($Load -eq "download"){
  for($k = 1; $k -le $Streams; $k++){
    $jobs += Start-Job -ArgumentList $Url,$UA -ScriptBlock {
      param($u,$ua)
      $end = (Get-Date).AddSeconds(100)
      while((Get-Date) -lt $end){
        $rem = [int][math]::Floor(($end - (Get-Date)).TotalSeconds)
        if($rem -lt 2){ break }
        & curl.exe -L -s -o NUL -A $ua --max-time $rem $u
      }
    }
  }
}

# Catat RSSI tiap detik selama ping berjalan
& (Join-Path $PSScriptRoot "rssi.ps1") -Point $Point -Dist $Dist -Sec 102

# Pastikan beban download berhenti
if($jobs.Count -gt 0){
  foreach($j in $jobs){
    Stop-Job $j -ErrorAction SilentlyContinue
    Remove-Job $j -Force -ErrorAction SilentlyContinue
  }
  Get-Process curl -ErrorAction SilentlyContinue | Stop-Process -Force
}

Write-Host "Titik $Point selesai. Sekarang klik Stop di Wireshark lalu simpan file-nya."
