# Mengubah semua file S*.pcapng di folder ini menjadi CSV (ICMP dan traffic)
$ts = "D:\wireshark\tshark.exe"
if(!(Test-Path $ts)){
  Write-Host "tshark tidak ditemukan di: $ts"
  Write-Host "Instal ulang Wireshark dan pastikan komponen TShark dicentang."
  exit
}
Set-Location $PSScriptRoot

$files = Get-ChildItem -Filter "S*.pcapng"
if($files.Count -eq 0){ Write-Host "Tidak ada file S*.pcapng di folder ini."; exit }

foreach($f in $files){
  $icmp = $f.BaseName + "_icmp.csv"
  $traf = $f.BaseName + "_traffic.csv"
  & $ts -r $f.FullName -Y "icmp" -T fields -E header=y -E "separator=," -E occurrence=f -e frame.time_epoch -e ip.src -e ip.dst -e icmp.type -e icmp.seq -e icmp.resptime | Out-File $icmp -Encoding ascii
  & $ts -r $f.FullName -Y "ip" -T fields -E header=y -E "separator=," -E occurrence=f -e frame.time_epoch -e frame.len -e ip.src -e ip.dst -e tcp.analysis.retransmission | Out-File $traf -Encoding ascii
  Write-Host "OK: $($f.Name)"
}
Write-Host "Selesai. Upload semua file *_icmp.csv, *_traffic.csv, rssi_log.csv, dan throughput.csv ke Colab."
