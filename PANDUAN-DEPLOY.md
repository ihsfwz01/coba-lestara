# Panduan deploy landing page Lestara ke Streamlit (untuk pemula)

Waktu yang dibutuhkan: sekitar 15–20 menit. Biaya: gratis.

## Isi folder

| File | Fungsi |
| --- | --- |
| `app.py` | Program Streamlit. Di sini Anda mengisi nomor WhatsApp. |
| `landing.html` | Seluruh isi dan tampilan halaman (teks, warna, gambar SVG). |
| `requirements.txt` | Daftar paket yang dipasang Streamlit Cloud (cukup `streamlit`). |
| `.streamlit/config.toml` | Warna latar aplikasi Streamlit agar menyatu dengan halaman. |
| `pratinjau/` | Tangkapan layar. Tidak wajib di-upload. |

> Folder `.streamlit` diawali titik, jadi di Windows/Mac bisa tersembunyi. Pastikan ikut ter-upload (lihat Langkah 3).

---

## Langkah 0 · Lengkapi bagian [ISI SENDIRI] dulu

Buka `landing.html` dengan Notepad / TextEdit / VS Code, cari tulisan `[ISI SENDIRI]` (Ctrl+F), lalu ganti dengan info asli:

1. **Ongkos kirim dan pemasangan** (di bawah kalkulator).
2. **Skema pembayaran ringan** (kartu hijau gelap di bagian "Ragu keluar Rp7,5 juta"). Isi hanya jika cicilan/DP memang sudah tersedia. Jika belum, hapus satu blok `<div class="doubt-card accent reveal">…</div>`.
3. **Jenis 6 sensor** (FAQ "Apa saja isi satu set alat IoE?").
4. **Apakah ERP bisa dipakai tanpa alat** (FAQ).

Lalu buka `app.py` dan isi nomor WhatsApp:

```python
WA_NUMBER = "6281234567890"   # ganti dengan nomor Anda, awali 62, tanpa + dan tanpa spasi
```

Selama `WA_NUMBER` masih kosong, tombol WhatsApp hanya menggulir ke bagian Kontak.

Catatan isi: angka pada kartu "Greenhouse A" di bagian atas adalah contoh tampilan dan sudah diberi label "Angka hanya contoh". Kalimat "jauh lebih murah dari produk luar" diambil dari keunggulan yang Anda sebutkan, tanpa angka perbandingan. Tidak ada testimoni atau jumlah pelanggan yang dikarang.

## (Opsional) Coba di komputer sendiri

Butuh Python 3.9+ terpasang.

```bash
pip install streamlit
streamlit run app.py
```

Browser akan terbuka di `http://localhost:8501`. Tekan Ctrl+C di terminal untuk berhenti.

## Langkah 1 · Buat akun GitHub

1. Buka https://github.com/signup dan daftar (gratis). Verifikasi email Anda.

## Langkah 2 · Buat repository baru

1. Setelah login, klik tombol **+** di kanan atas → **New repository**.
2. **Repository name**: misalnya `lestara-landing`.
3. Pilih **Public** (paling mudah untuk Streamlit Community Cloud versi gratis).
4. Centang **Add a README file**, lalu klik **Create repository**.

## Langkah 3 · Upload file

1. Di halaman repository, klik **Add file** → **Upload files**.
2. Seret (drag) **`app.py`, `landing.html`, dan `requirements.txt`** ke kotak upload.
3. Klik **Commit changes**.
4. Sekarang buat file konfigurasi: klik **Add file** → **Create new file**.
   - Di kolom nama, ketik persis: `.streamlit/config.toml` (garis miring otomatis membuat folder).
   - Salin isi file `.streamlit/config.toml` dari folder ini ke kotak teks.
   - Klik **Commit changes**.

Hasil akhirnya, repository berisi: `app.py`, `landing.html`, `requirements.txt`, `README.md`, dan folder `.streamlit`.

## Langkah 4 · Hubungkan ke Streamlit Community Cloud

1. Buka https://share.streamlit.io lalu klik **Continue with GitHub**. Izinkan akses yang diminta.
2. Klik **Create app** (pojok kanan atas) → pilih **Deploy a public app from GitHub** / **Yup, I have an app**.
3. Isi formulir:
   - **Repository**: `nama-akun-anda/lestara-landing`
   - **Branch**: `main`
   - **Main file path**: `app.py`
   - **App URL** (opsional): ketik nama alamat, misalnya `lestara` → hasilnya `https://lestara.streamlit.app` jika nama itu masih tersedia.
4. Klik **Deploy**. Tunggu 1–3 menit sampai halaman tampil.

## Langkah 5 · Mengubah isi di kemudian hari

1. Buka repository di GitHub → klik file (misal `landing.html`) → ikon pensil **Edit**.
2. Ubah teks → **Commit changes**.
3. Streamlit otomatis memperbarui aplikasi dalam 1–2 menit. Jika belum berubah, buka aplikasi → menu **⋮** / **Manage app** → **Reboot app**.

Mengubah warna: semua warna ada di bagian `:root` paling atas `landing.html` (baris yang diawali `--color-`). Ganti di sana, seluruh halaman ikut berubah.

## Masalah yang sering terjadi

| Gejala | Penyebab & solusi |
| --- | --- |
| Error `FileNotFoundError: landing.html` | `landing.html` belum di-upload atau namanya berbeda (huruf besar/kecil berpengaruh). |
| Halaman tampil kecil/terpotong | Muat ulang (refresh). Pastikan `app.py` yang dipakai adalah versi dari folder ini. |
| Tombol WhatsApp tidak membuka WA | `WA_NUMBER` masih kosong atau berisi `+`/spasi/awalan `0`. Gunakan format `628…`. |
| Aplikasi "tertidur" setelah lama tidak dibuka | Wajar di Streamlit gratis. Pengunjung cukup klik tombol untuk membangunkannya. |
| Ingin domain sendiri (lestara.co.id) | Streamlit Community Cloud tidak mendukung domain kustom. `landing.html` bisa langsung dipasang di hosting statis seperti Netlify, Vercel, atau GitHub Pages bila suatu saat dibutuhkan. |

## Tentang aset

Semua ilustrasi (greenhouse, kandang, panel surya, ikon) dibuat sebagai SVG/CSS langsung di dalam `landing.html`, bukan foto berhak cipta dan bukan gambar AI, jadi tidak perlu label "dibuat dengan AI". Huruf memakai Google Fonts (Bricolage Grotesque, Instrument Sans, JetBrains Mono) yang berlisensi bebas (SIL Open Font License).
