import inquirer
from datetime import datetime
from prettytable import PrettyTable
from colored import fore, Style
from utils import (clear_terminal, input_teks, input_teks_opsional, input_angka,
                   enter, rupiah, pesan_error, pesan_sukses)
from data import tabungan

# Pilihan urutan yang tersedia di menu "Urutkan"
DAFTAR_URUTAN = ["Terbaru", "Nama (A-Z)", "Target terbesar", "Progres tertinggi"]


# ---------- Fungsi bantu ----------

def waktu_sekarang():
    # Contoh hasil: "2026-11-26 01:07:17"
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def buat_id():
    # ID dibuat berurutan: T001, T002, T003, ...
    # Kumpulkan nomor yang sudah dipakai ke dalam set (kumpulan data unik)
    nomor_terpakai = set()
    for id_tabungan in tabungan:
        nomor = int(id_tabungan[1:])  # "T005" -> ambil "005" -> 5
        nomor_terpakai.add(nomor)

    # Kalau belum ada tabungan sama sekali, mulai dari 0
    if len(nomor_terpakai) == 0:
        nomor_terbesar = 0
    else:
        nomor_terbesar = max(nomor_terpakai)

    return f"T{nomor_terbesar + 1:03d}"


def perbarui_status(data):
    # Status "Tercapai" kalau uang terkumpul sudah mencapai target
    if data["terkumpul"] >= data["target"]:
        data["status"] = "Tercapai"
    else:
        data["status"] = "Berlangsung"


def format_progres(data):
    # Contoh: "Rp48.000/Rp1.000.000"
    return f"{rupiah(data['terkumpul'])}/{rupiah(data['target'])}"


# Tiga fungsi kecil di bawah ini dipakai untuk mengurutkan.
# "item" adalah pasangan (id_tabungan, data), jadi item[1] adalah datanya.
def kunci_tanggal(item):
    return item[1]["tanggal_dibuat"]


def kunci_nama(item):
    return item[1]["nama"].lower()


def kunci_target(item):
    return item[1]["target"]


def kunci_progres(item):
    return item[1]["terkumpul"] / item[1]["target"]


def ambil_tabungan(username, kata_kunci="", urutan="Terbaru"):
    # Ambil semua tabungan milik username yang namanya cocok dengan kata kunci
    hasil = []
    for id_tabungan, data in tabungan.items():
        milik_user = data["pemilik"] == username
        nama_cocok = kata_kunci in data["nama"].lower()
        if milik_user and nama_cocok:
            hasil.append((id_tabungan, data))

    # Urutkan sesuai pilihan
    if urutan == "Terbaru":
        hasil.sort(key=kunci_tanggal, reverse=True)
    elif urutan == "Nama (A-Z)":
        hasil.sort(key=kunci_nama)
    elif urutan == "Target terbesar":
        hasil.sort(key=kunci_target, reverse=True)
    elif urutan == "Progres tertinggi":
        hasil.sort(key=kunci_progres, reverse=True)

    return hasil


def pilih_tabungan(daftar):
    # Tampilkan pilihan tabungan, kembalikan ID yang dipilih (atau None)
    pilihan = []
    for id_tabungan, data in daftar:
        pilihan.append((f"{data['nama']} ({data['status']})", id_tabungan))
    pilihan.append(("Kembali", None))

    jawaban = inquirer.prompt([inquirer.List("id", message="Pilih tabungan", choices=pilihan)])

    if jawaban is None:  # pengguna menekan Ctrl+C
        return None
    return jawaban["id"]


# ---------- Tampilan ----------

def tampilkan_tabel(daftar):
    tabel = PrettyTable(["No", "Nama", "Terkumpul/Target", "Status"])
    tabel.align["Nama"] = "l"
    tabel.align["Terkumpul/Target"] = "r"

    nomor = 1
    for id_tabungan, data in daftar:
        tabel.add_row([nomor, data["nama"], format_progres(data), data["status"]])
        nomor += 1
    print(tabel)


def tampilkan_detail(id_tabungan):
    data = tabungan[id_tabungan]

    # Persen progres, maksimal 100%
    persen = data["terkumpul"] / data["target"] * 100
    if persen > 100:
        persen = 100

    # Kuning untuk "Berlangsung", hijau untuk "Tercapai"
    if data["status"] == "Berlangsung":
        warna = 11
    else:
        warna = 10

    print("==========================================")
    print(f"  {data['nama']}")
    print("==========================================")
    print(f"Terkumpul      : {format_progres(data)} ({persen:.1f}%)")
    print(f"Status         : {fore(warna)}{data['status']}{Style.reset}")
    print(f"Tanggal dibuat : {data['tanggal_dibuat']}")
    print("\nRiwayat transaksi:")

    if not data["riwayat"]:  # riwayat kosong
        print("Belum ada transaksi.")
        return

    tabel = PrettyTable(["Tanggal", "Jenis", "Jumlah", "Keterangan"])
    tabel.align["Jumlah"] = "r"
    tabel.align["Keterangan"] = "l"

    for catatan in data["riwayat"]:
        if catatan["jenis"] == "setoran":
            tanda = "+"
        else:
            tanda = "-"
        tabel.add_row([catatan["tanggal"], catatan["jenis"],
                       tanda + rupiah(catatan["jumlah"]), catatan["keterangan"]])
    print(tabel)


# ---------- Fitur utama ----------

def buat_tabungan(username):
    clear_terminal()
    print("==========================================")
    print("               BUAT TABUNGAN              ")
    print("==========================================")

    try:
        nama = input_teks("Nama Tabungan: ")
        target = input_angka("Target (Angka): Rp")

        # Kalau sampai sini, berarti input valid -> simpan tabungan baru
        tabungan[buat_id()] = {"pemilik": username,
                               "nama": nama,
                               "target": target,
                               "terkumpul": 0,
                               "tanggal_dibuat": waktu_sekarang(),
                               "status": "Berlangsung",
                               "riwayat": []}
        pesan_sukses("\nTabungan berhasil ditambahkan!")

    except ValueError as e:  # input kosong / bukan angka
        pesan_error(f"\nGagal membuat tabungan, {e}")

    except KeyboardInterrupt:  # pengguna menekan Ctrl+C
        pesan_error("\nPembuatan tabungan dibatalkan!")

    enter("Tekan Enter untuk kembali ke menu...")


def lihat_tabungan(username):
    # Kalau belum punya tabungan sama sekali
    if not ambil_tabungan(username):
        clear_terminal()
        pesan_error("Kamu belum punya tabungan!")
        enter()
        return

    kata_kunci = ""
    urutan = "Terbaru"

    while True:
        clear_terminal()
        daftar = ambil_tabungan(username, kata_kunci, urutan)

        print("====================================================================")
        print("                          DAFTAR TABUNGAN                           ")
        print("====================================================================")
        if kata_kunci == "":
            print(f"Pencarian: - | Urutan: {urutan}\n")
        else:
            print(f"Pencarian: {kata_kunci} | Urutan: {urutan}\n")

        if daftar:
            tampilkan_tabel(daftar)
            print()
        else:
            print("Tidak ada tabungan yang cocok.")
            print()

        pertanyaan = [inquirer.List("aksi",
                                    message="Pilih aksi",
                                    choices=[" Lihat detail", " Cari nama", " Urutkan", " Reset", " Kembali"])]
        jawaban = inquirer.prompt(pertanyaan)

        if jawaban is None or jawaban["aksi"] == " Kembali":
            break

        elif jawaban["aksi"] == " Lihat detail":
            if not daftar:
                pesan_error("\nTidak ada tabungan untuk dilihat!")
                enter()
                continue

            id_tabungan = pilih_tabungan(daftar)
            if id_tabungan is not None:
                clear_terminal()
                tampilkan_detail(id_tabungan)
                enter("Tekan Enter untuk kembali...")

        elif jawaban["aksi"] == " Cari nama":
            kata_kunci = input("\nKata kunci (kosongkan untuk semua): ").strip().lower()

        elif jawaban["aksi"] == " Urutkan":
            pilihan = inquirer.prompt([inquirer.List("urutan",
                                                     message="Urutkan berdasarkan",
                                                     choices=DAFTAR_URUTAN)])
            if pilihan:
                urutan = pilihan["urutan"]

        elif jawaban["aksi"] == " Reset":
            kata_kunci = ""
            urutan = "Terbaru"


def transaksi(id_tabungan, jenis):
    # jenis berisi "setoran" atau "penarikan"
    data = tabungan[id_tabungan]

    clear_terminal()
    print("==========================================")
    print(f"        {jenis.upper()} - {data['nama']}")
    print("==========================================")
    print(f"Terkumpul: {format_progres(data)}\n")

    # Kalau target sudah tercapai, setoran tidak boleh
    if jenis == "setoran" and data["status"] == "Tercapai":
        pesan_error("Target sudah tercapai, tidak bisa menyetor lagi!")
        enter("Tekan Enter untuk kembali ke menu...")
        return

    try:
        jumlah = input_angka("Jumlah: Rp")

        if jenis == "penarikan" and jumlah > data["terkumpul"]:
            raise ValueError("saldo tidak cukup!")

        keterangan = input_teks_opsional("Keterangan (opsional, Enter untuk lewati): ")

        # Kalau sampai sini, berarti input valid -> catat transaksinya
        if jenis == "setoran":
            data["terkumpul"] += jumlah
        else:
            data["terkumpul"] -= jumlah

        data["riwayat"].append({"tanggal": waktu_sekarang(),
                                "jenis": jenis,
                                "jumlah": jumlah,
                                "keterangan": keterangan})
        perbarui_status(data)
        pesan_sukses(f"\n{jenis.capitalize()} berhasil!")

    except ValueError as e:  # input salah / saldo tidak cukup
        pesan_error(f"\nGagal melakukan {jenis}, {e}")

    except KeyboardInterrupt:  # pengguna menekan Ctrl+C
        pesan_error(f"\n{jenis.capitalize()} dibatalkan!")

    enter("Tekan Enter untuk kembali ke menu...")


def hapus_tabungan(id_tabungan):
    clear_terminal()
    konfirmasi = inquirer.prompt([inquirer.Confirm("ya",
                                                   message=f"Yakin hapus {tabungan[id_tabungan]['nama']}?",
                                                   default=False)])

    # konfirmasi bernilai None kalau Ctrl+C; "ya" bernilai True kalau pengguna setuju
    if konfirmasi is not None and konfirmasi["ya"]:
        del tabungan[id_tabungan]
        pesan_sukses("Tabungan berhasil dihapus!")
    else:
        pesan_error("Penghapusan dibatalkan!")

    enter("Tekan Enter untuk kembali ke menu...")


def kelola_tabungan(username):
    clear_terminal()
    daftar = ambil_tabungan(username)

    if not daftar:
        pesan_error("Kamu belum punya tabungan!")
        enter()
        return

    id_tabungan = pilih_tabungan(daftar)
    if id_tabungan is None:
        return

    clear_terminal()
    data = tabungan[id_tabungan]
    print(f"{data['nama']}: {format_progres(data)}")

    if data["status"] == "Tercapai":
        print("Catatan: target sudah tercapai, kamu hanya bisa melakukan penarikan.")
    print()

    pertanyaan = [inquirer.List("aksi",
                                message="Kelola tabungan",
                                choices=[" Setor", " Tarik", " Hapus tabungan", " Kembali"])]
    jawaban = inquirer.prompt(pertanyaan)

    if jawaban is None or jawaban["aksi"] == " Kembali":
        return

    elif jawaban["aksi"] == " Setor":
        transaksi(id_tabungan, "setoran")

    elif jawaban["aksi"] == " Tarik":
        transaksi(id_tabungan, "penarikan")

    elif jawaban["aksi"] == " Hapus tabungan":
        hapus_tabungan(id_tabungan)