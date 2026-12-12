# QoS Wi-Fi Perpustakaan Universitas Sriwijaya

Pengukuran *Quality of Service* (latency, jitter, packet loss, throughput, dan kuat sinyal/RSSI) pada Wi-Fi **`@net-unsri-new`** (5 GHz) di Perpustakaan Universitas Sriwijaya, ditambah rancangan topologi jaringannya di Cisco Packet Tracer. Tugas Jaringan Komputer (UTS).

**Penyusun:** Abdul Karim (09011282429038) · Alya Adhwa Faizah (09011182429011)

<p align="center">
  <a href="poster/poster_qos_a4.pdf"><img src="poster/poster_qos_a4.png" alt="Poster: QoS Analysis on Computer Networks, Wi-Fi Perpustakaan Universitas Sriwijaya" width="640"></a>
</p>

<p align="center">
  <a href="poster/poster_qos_a4.pdf"><b>Poster A4 (PDF)</b></a> ·
  <a href="poster/poster_qos_a4.png">A4 (PNG)</a> ·
  <a href="poster/poster_qos_a3.pdf"><b>Poster A3 (PDF)</b></a> ·
  <a href="poster/poster_qos_a3.png">A3 (PNG)</a> ·
  <a href="https://comnets.ilkom.unsri.ac.id/poster/5b3dac51-fb93-4720-ae99-37a944cc103f">Lihat di Comnets</a>
</p>

## Apa yang diukur?

Satu laptop di **satu posisi tetap** di perpustakaan, diukur pada 3 waktu dan 3 kondisi (3 × 3 = **9 pengukuran**, masing-masing ±100 ping ke gateway dan ke `8.8.8.8`, RSSI tiap detik, plus satu Ookla Speedtest per sesi):

| | Pagi (S1, ~09:49) | Siang (S2, ~12:48) | Sore (S3, ~14:51) |
|---|:---:|:---:|:---:|
| **Idle** (tidak ada aktivitas) | ✓ | ✓ | ✓ |
| **Call** (panggilan WhatsApp) | ✓ | ✓ | ✓ |
| **Download** (unduhan besar paralel) | ✓ | ✓ | ✓ |

Pertanyaan yang dijawab: seberapa baik QoS saat idle, berapa delay tambahan dari panggilan WhatsApp, seberapa besar dampak unduhan besar, dan apakah hasilnya berbeda antara pagi, siang, dan sore.

## Hasil singkat

Median latency ke internet (`8.8.8.8`), dalam ms, beserta **indeks & kategori ETSI TIPHON** (rata-rata indeks Delay, Jitter, dan Packet Loss pada skala 1–4). Angka dalam kurung pada latency = tambahan dibanding idle pada sesi yang sama.

| Sesi | Idle | Panggilan WhatsApp | Unduhan besar |
|---|:---:|:---:|:---:|
| S1 (pagi) | 28.1 · **3.67** (Good) | 33.6 (+5.5) · **3.67** (Good) | **185.1 (+157.0) · 2.33 (Medium)** |
| S2 (siang) | 27.0 · **3.33** (Good) | 31.0 (+4.0) · **3.33** (Good) | 38.4 (+11.4) · **3.33** (Good) |
| S3 (sore) | 16.1 · **3.67** (Good) | 22.9 (+6.8) · **3.33** (Good) | 24.3 (+8.2) · **3.33** (Good) |

- **Idle:** median latency ke internet 16–28 ms (ETSI TIPHON *Very Good*), indeks keseluruhan **3.33–3.67 (*Good*)**, sinyal stabil di −55 sampai −63 dBm.
- **Panggilan WhatsApp** hanya menambah **+4 sampai +7 ms**, tetap **Good** (indeks internet **3.33–3.67**, gateway **3.00–3.67** termasuk loss gateway S3 call 4% *Medium*), jadi aman dipakai di Wi-Fi ini.
- **Unduhan besar** adalah titik lemahnya. Di S1 median latency naik ke 185 ms (*Good*), jitter 122 ms internet (*Medium*) dan 142 ms gateway (*Poor*), serta packet loss 4–5 % (*Medium*), sehingga indeks TIPHON turun ke **2.33** (internet) dan **2.00** (gateway) — kategori ***Medium***. Di S2 dan S3 unduhan yang sama hanya menambah 8–11 ms dan tetap **Good** (indeks **3.33**).
- **Ping dalam kategori TIPHON *Very Good* (< 150 ms)** (gabungan 3 sesi, target `8.8.8.8`): **99 %** saat idle, **97 %** saat call, **78 %** saat download (di S1 download hanya 41 % yang < 150 ms).
- **Standar penilaian (ETSI TIPHON):** Delay `< 150` / `150–300` / `300–450` / `> 450 ms`; Jitter `0` / `> 0–75` / `75–125` / `> 125 ms`; Packet Loss `0 %` / `> 0–3 %` / `> 3–15 %` / `> 15 %` (indeks 4 = *Very Good*, 3 = *Good*, 2 = *Medium*, 1 = *Poor*). Indeks gabungan: `3.8–4.0` *Very Good*, `3.0–3.79` *Good*, `2.0–2.99` *Medium*, `1.0–1.99` *Poor*. Delay menggunakan **median RTT ICMP** (kategori TIPHON tetap identik bila memakai rata-rata/mean RTT). Throughput dilaporkan terpisah karena kondisi `idle` dan `call` memang berbeban rendah secara desain.
- **Hati-hati membaca S1:** S1 terlayani AP dan channel yang berbeda (channel 153, sedangkan S2 dan S3 channel 52), jadi selisihnya tidak bisa dipastikan hanya karena waktu. Dugaan penyebab lonjakan S1 adalah antrean yang penuh saat unduhan (*bufferbloat*), tetapi ini belum diuji.
- **Keterbatasan:** satu posisi, satu perangkat, ±100 ping per pengukuran (1 ping hilang = 1 %). Speedtest Ookla S3 hanya 5.4 Mbps padahal unduhan sebenarnya 62 Mbps, jadi hasil speedtest tidak dipakai sebagai ukuran kapasitas.

## Isi repo

```
.
├── poster/        Poster A4 & A3 (PNG + PDF)
├── pengukuran/    Skrip pengambilan data, log mentah, screenshot
├── analisis/      Notebook analisis, tabel hasil, grafik
├── topologi/      Topologi jaringan di Cisco Packet Tracer
└── README.md
```

| Folder | Isi |
|---|---|
| `poster/` | `poster_qos_a4.png` / `.pdf` (A4) dan `poster_qos_a3.png` / `.pdf` (A3, siap cetak) |
| `pengukuran/` | Skrip PowerShell: `titik.ps1` (satu titik ukur), `rssi.ps1` (log RSSI), `cek_link.ps1` (cari link unduhan yang bisa dipakai), `konversi.ps1` (pcapng → CSV). Log mentah `rssi_log.csv` dan `throughput.csv`, folder `screenshot/` (Ookla dan Wireshark), serta `qr-drive.png` (QR ke data mentah) |
| `analisis/` | `analisis_qos_fixed.ipynb` (notebook final), `summary.csv` (ringkasan 9 pengukuran), `ping_detail.csv` (1.800 baris, satu baris per ping), dan `grafik/` (`fig1` sampai `fig8`) |
| `topologi/` | `Topologi_Perpus_Unsri_InterVLAN.pkt` (file Packet Tracer) dan gambar topologi (lihat bagian Topologi) |

Isi `analisis/grafik/`:

| File | Isi |
|---|---|
| `fig1_latency_candle.png`, `fig2_latency_timeline.png` | Sebaran dan perubahan latency per pengukuran |
| `fig3_scorecard.png` | Scorecard QoS 9 pengukuran menurut standar **ETSI TIPHON** (+ kolom indeks TIPHON) |
| `fig4_load_effect.png` | Efek beban: tambahan delay dan jitter dibanding idle |
| `fig5_capacity_traffic.png` | Kapasitas dan trafik |
| `fig6_rssi.png` | Kuat sinyal (RSSI) |
| `fig7_ping_quality_donut.png`, `fig8_ping_quality_bars.png` | Proporsi kualitas ping menurut kategori Delay **ETSI TIPHON** (*Very Good / Good / Medium / Poor / Lost*) |

## Cara mengulang

1. **Ukur** (PowerShell, jalankan dari folder `pengukuran/`; Wireshark merekam ke `S*_*.pcapng`):
   ```powershell
   cd pengukuran
   .\titik.ps1 -Point S1_idle                       # idle
   .\titik.ps1 -Point S1_call                       # saat panggilan WhatsApp berjalan
   .\titik.ps1 -Point S1_download -Load download    # saat unduhan besar
   ```
   `.\cek_link.ps1` membantu mencari link unduhan yang tidak diblokir di jaringan itu (pakai dengan `-Url <link>`).
2. **Konversi:** `.\konversi.ps1` mengubah semua `S*.pcapng` di folder itu menjadi `*_icmp.csv` dan `*_traffic.csv`. Butuh `tshark`; ubah path-nya di baris 2 skrip (`D:\wireshark\tshark.exe`).
3. **Analisis:** buka notebook di Colab, upload CSV (`*_icmp.csv`, `*_traffic.csv`, `rssi_log.csv`, `throughput.csv`; sudah tersedia di folder `CSV/` di Drive, lihat bagian Data mentah), lalu *Run all*. Hasilnya `summary.csv`, `ping_detail.csv`, dan `fig1` sampai `fig8`.

   [![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/XPPawto/library-wifi-qos-data/blob/main/analisis/analisis_qos_fixed.ipynb)

## Data mentah

CSV hasil konversi (input notebook, total ±70 MB) tidak ikut di GitHub, jadi dibagikan lewat Google Drive:

**[Folder Google Drive data mentah](https://drive.google.com/drive/folders/1jyOkW73MgmNATk7dyiuT1sUwDLbx0dcU?usp=sharing)** atau scan:

<img src="pengukuran/qr-drive.png" alt="QR ke folder Google Drive data mentah" width="140">

Isi folder Drive:

- `CSV/` — 20 file: `S*_*_icmp.csv`, `S*_*_traffic.csv`, `rssi_log.csv`, `throughput.csv`
- `Script/` — salinan 4 skrip pengukuran (sama dengan folder `pengukuran/` di repo ini)

Capture mentah `*.pcapng` (±1,5 GB) tidak diunggah, hanya ada di komputer penyusun. Repo ini hanya berisi kode, hasil analisis, grafik, poster, dan topologi.

## Topologi (Cisco Packet Tracer)

Inter-VLAN dengan *router-on-a-stick*: `R-UNSRI-GW` menjadi gateway semua VLAN sekaligus DHCP dan PAT ke internet.

- **VLAN 10** (mahasiswa, Wi-Fi 5 GHz): `10.8.136.0/23`, lewat AP lantai 1 dan lantai 2
- **VLAN 20** (staf perpustakaan): `10.8.138.0/24`
- **VLAN 30** (server perpustakaan): `10.8.139.0/24`
- **ACL:** VLAN 10 diblokir ke VLAN 20, tetapi boleh ke VLAN 30 (server) dan internet

<img src="topologi/topologi_pt_english.png" alt="Topologi jaringan perpustakaan Universitas Sriwijaya di Cisco Packet Tracer" width="760">

| File | Isi |
|---|---|
| `Topologi_Perpus_Unsri_InterVLAN.pkt` | File Packet Tracer |
| `topologi_pt_english.png` | Gambar topologi berlabel Inggris (dipakai di poster) |
| `topologi_perpus_unsri.png` | Tangkapan layar Packet Tracer berlabel Indonesia |
| `topologi_perpus_unsri_poster.png`, `buat_topologi_poster.py` | Versi gambar ulang dengan matplotlib (tidak dipakai di poster akhir) |

## Catatan penting

- **Jangan buka CSV di Excel lalu simpan ulang.** Excel (locale Indonesia) merusak titik desimal: epoch jadi bilangan bulat dan `icmp.resptime` jadi 10× lebih besar. Notebook sudah memulihkan ini, tetapi lebih aman memakai CSV langsung dari `konversi.ps1`.
- `rssi_log.csv` dan `throughput.csv` di `pengukuran/` adalah versi mentah dari skrip. Versi di paket CSV untuk Colab (di Drive) adalah hasil simpan ulang Excel.
- Waktu speedtest S1 dan S2 diasumsikan tepat setelah scan; S3 +30 menit. Ubah di `OFFSET_SPEEDTEST_MENIT` pada notebook bila berbeda.
- `retrans_pct` di notebook = retransmisi TCP / semua frame laptop. Hanya layak dibandingkan antar kondisi download.
- Packet Tracer: SSID AP memakai `Default` karena laptop PT tidak bisa bergabung ke SSID lain lewat otomasi.

## Alat yang dipakai

Wireshark / tshark · Windows PowerShell · Ookla Speedtest · Python (pandas, numpy, matplotlib, seaborn) di Google Colab · Cisco Packet Tracer
