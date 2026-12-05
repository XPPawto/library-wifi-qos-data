# Project Jarkom: QoS WiFi Perpustakaan Universitas Sriwijaya

Pengukuran QoS (latency, jitter, packet loss, throughput, RSSI) pada WiFi `@net-unsri-new`, 5 GHz,
di satu posisi tetap. Desain: 3 sesi (S1 pagi ~09:49, S2 siang ~12:48, S3 sore ~14:51) x 3 kondisi
(idle, call, download) = 9 pengukuran. Plus topologi Packet Tracer dengan inter-VLAN.

## Struktur folder

| Folder | Isi |
|---|---|
| `01_pengukuran/` | Skrip PowerShell (`titik.ps1`, `rssi.ps1`, `cek_link.ps1`, `konversi.ps1`), capture mentah `S*_*.pcapng`, `rssi_log.csv` dan `throughput.csv` mentah, `screenshot/` (Ookla + Wireshark) |
| `02_csv/` | CSV hasil `konversi.ps1`, input notebook (20 file). **Tidak ada di GitHub** (terlalu besar), data mentah dibagikan terpisah (lihat `03_analisis/qr-drive.png` atau tanyakan pemilik repo) |
| `03_analisis/` | `analisis_qos_fixed.ipynb` (notebook final), `summary.csv`, `ping_detail.csv`, grafik `fig1..fig8`, poster final (`poster_final_a4.png` dan `.pdf`, ukuran A4) |
| `04_topologi/` | `Topologi_Perpus_Unsri_InterVLAN.pkt` (Packet Tracer), gambar topologi (`topologi_pt_english.png` dipakai di poster), `buat_topologi_poster.py` |
| `05_referensi/` | Contoh dan bahan dari dosen |
| `arsip_lama/` | Hasil lama (**angkanya salah**, jangan dipakai), latihan, draft poster |

> **Isi repo ini** hanya kode, hasil analisis, grafik, poster, dan topologi. Tidak ikut di GitHub: capture `*.pcapng` (ratusan MB), `02_csv/`, `05_referensi/`, dan `arsip_lama/`.

## Alur kerja

1. **Ukur:** `01_pengukuran/titik.ps1` per titik (ping gateway + 8.8.8.8, RSSI tiap detik), Wireshark merekam ke `S*_*.pcapng`.
2. **Konversi:** `01_pengukuran/konversi.ps1` mengubah pcapng menjadi `*_icmp.csv` dan `*_traffic.csv` (butuh `D:\wireshark\tshark.exe`).
   Pindahkan hasilnya ke `02_csv/`.
3. **Analisis:** upload isi `02_csv/` ke Colab, jalankan `03_analisis/analisis_qos_fixed.ipynb` (Run all). Hasil: `summary.csv` + grafik.
4. **Poster:** pakai `fig3_scorecard.png` dan `fig4_load_effect.png` dari `03_analisis/`, serta `04_topologi/topologi_pt_english.png`. Hasil akhir: `03_analisis/poster_final_a4.png` / `.pdf`.

## Catatan penting

- **Jangan buka CSV di Excel lalu simpan ulang.** Excel (locale Indonesia) merusak titik desimal: epoch jadi bilangan bulat
  dan `icmp.resptime` jadi 10x lebih besar. Notebook sudah memulihkan ini, tetapi lebih aman memakai CSV langsung dari `konversi.ps1`.
- Versi `rssi_log.csv` dan `throughput.csv` di `01_pengukuran/` adalah mentah dari skrip; yang di `02_csv/` hasil simpan ulang Excel.
- Waktu speedtest S1 dan S2 diasumsikan tepat setelah scan; S3 +30 menit. Ubah di `OFFSET_SPEEDTEST_MENIT` pada notebook bila berbeda.
- S1 memakai AP/channel berbeda (channel 153) dari S2 dan S3 (channel 52), jadi perbedaan S1 tidak bisa dipastikan karena waktu saja.
- `retrans_pct` di notebook = retransmisi TCP / semua frame laptop. Hanya layak dibandingkan antar kondisi download.
- Packet Tracer: SSID AP memakai `Default` karena laptop PT tidak bisa bergabung ke SSID lain lewat otomasi.


