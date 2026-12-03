# Tabungan Impian

Aplikasi manajemen tabungan berbasis terminal (CLI) menggunakan Python. Pengguna dapat membuat akun, membuat target tabungan, mencatat setoran dan penarikan, mencari dan mengurutkan tabungan, serta melihat riwayat transaksi.

## Fitur

- Register dan login (username tidak peka huruf besar/kecil)
- Buat tabungan dengan nama dan target (mendukung format `50000000` atau `50.000.000`)
- Lihat daftar tabungan dalam tabel, dengan pencarian nama dan 4 pilihan urutan
  (Terbaru, Nama A-Z, Target terbesar, Progres tertinggi)
- Lihat detail tabungan beserta riwayat transaksi
- Setor dan tarik dana (status otomatis berubah: *Berlangsung* / *Tercapai*)
- Hapus tabungan dengan konfirmasi

## Persyaratan

- **Python 3.12 atau lebih baru** (kode di `tabungan.py` memakai f-string bersarang dengan tanda kutip yang sama, yang baru didukung mulai Python 3.12)
- Pustaka pihak ketiga:
  - `inquirer`
  - `prettytable`
  - `colored`

## Instalasi

1. Pastikan semua file berada dalam satu folder:
   tabungan-impian/
   ├── main.py
   ├── auth.py
   ├── menu.py
   ├── tabungan.py
   ├── utils.py

2. (Opsional, disarankan) Buat virtual environment:

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. Pasang dependensi:

   ```bash
   pip install inquirer prettytable colored
   ```

## Menjalankan Program

Dari dalam folder proyek, jalankan:

```bash
python main.py
```

Di beberapa sistem perintahnya `python3 main.py`.

## Cara Penggunaan

- Gunakan tombol **panah atas/bawah** untuk memilih menu, lalu tekan **Enter**.
- Tekan **Ctrl+C** saat mengisi input untuk membatalkan proses.

### Akun contoh

| Username | Password |
|----------|----------|
| `tester` | `123`    |

Akun ini sudah memiliki satu tabungan contoh (`Tabungan Tester`). Kamu juga bisa membuat akun sendiri lewat menu **Register**.

### Alur singkat

1. Pilih **Register** untuk membuat akun, atau **Login** jika sudah punya.
2. Di menu utama, pilih:
   - **Buat tabungan**: isi nama dan target.
   - **Lihat tabungan**: lihat daftar, cari, urutkan, dan buka detail.
   - **Kelola tabungan**: pilih tabungan, lalu setor, tarik, atau hapus.
   - **Logout**: kembali ke menu awal.

## Aturan Program

- Input tidak boleh kosong.
- Angka harus bilangan bulat lebih dari 0.
- Penarikan tidak boleh melebihi saldo.
- Setoran tidak bisa dilakukan jika status sudah *Tercapai* (penarikan tetap bisa).
- Jika setelah penarikan saldo turun di bawah target, status kembali menjadi *Berlangsung*.

## Struktur Kode

| File | Fungsi |
|------|--------|
| `main.py` | Titik masuk program dan menu awal |
| `auth.py` | Register dan login |
| `menu.py` | Menu utama setelah login |
| `tabungan.py` | Logika tabungan (buat, lihat, setor/tarik, hapus) |
| `utils.py` | Fungsi bantu (validasi input, format Rupiah, pesan berwarna) |
| `data.py` | Penyimpanan data di memori |

## Catatan Penting

- **Data tidak disimpan permanen.** Semua akun dan tabungan tersimpan di memori dan akan hilang saat program ditutup.
- Password disimpan sebagai teks biasa (hanya untuk keperluan pembelajaran).

## Pemecahan Masalah

| Masalah | Solusi |
|---------|--------|
| `SyntaxError` di `tabungan.py` pada baris `print(f"Status ...")` | Versi Python terlalu lama. Gunakan Python 3.12+ |
| `ModuleNotFoundError: No module named 'inquirer'` (atau `prettytable` / `colored`) | Jalankan `pip install inquirer prettytable colored` |
| Warna atau karakter aneh di terminal | Gunakan terminal modern (Windows Terminal, PowerShell, atau terminal bawaan macOS/Linux) |
| Menu tidak bisa dipilih dengan panah | Jalankan di terminal asli, bukan di konsol bawaan editor tertentu |
