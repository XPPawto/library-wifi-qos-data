param([string]$Point="P1",[int]$Dist=1,[int]$Sec=100)

# Log disimpan di folder yang sama dengan skrip ini
$out = Join-Path $PSScriptRoot "rssi_log.csv"
if(!(Test-Path $out)){
  "timestamp,point,distance_m,bssid,channel,rx_mbps,signal_pct,rssi_dbm,ssid,band" | Out-File $out -Encoding ascii
}

function Get-Val($txt,$label){
  $m=[regex]::Match($txt,"(?m)^\s*$label\s*:\s*(.+?)\s*$")
  if($m.Success){$m.Groups[1].Value}else{""}
}

for($i=0;$i -lt $Sec;$i++){
  $wl    = netsh wlan show interfaces | Out-String
  $sig   = (Get-Val $wl "Signal") -replace '%',''
  $rssi  = Get-Val $wl "Rssi"
  if($rssi -eq "" -and $sig -ne ""){ $rssi = [int]$sig/2-100 }   # cadangan jika tidak ada baris Rssi
  $bssid = Get-Val $wl "AP BSSID"
  $ch    = Get-Val $wl "Channel"
  $rx    = Get-Val $wl "Receive rate \(Mbps\)"
  $ssid  = Get-Val $wl "SSID"
  $band  = Get-Val $wl "Band"
  "$(Get-Date -Format s),$Point,$Dist,$bssid,$ch,$rx,$sig,$rssi,$ssid,$band" | Out-File $out -Append -Encoding ascii
  Start-Sleep -Seconds 1
}
Write-Host "Selesai: $Point ($Dist m), $Sec detik tercatat di $out"
