import inquirer
from datetime import datetime
from prettytable import PrettyTable
from utils import (clear_terminal, input_teks, input_teks_opsional, input_angka,
                   enter, rupiah, pesan_error, pesan_sukses)
from data import tabungan
from colored import fore, Style

URUTAN = {
    "Terbaru": (lambda d: d["tanggal_dibuat"], True),
    "Nama (A-Z)": (lambda d: d["nama"].lower(), False),
    "Target terbesar": (lambda d: d["target"], True),
    "Progres tertinggi": (lambda d: d["terkumpul"] / d["target"], True),
}

def waktu_sekarang():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def buat_id():
    nomor = max((int(id_[1:]) for id_ in tabungan), default=0) + 1
    return f"T{nomor:03d}"

def perbarui_status(data):
    data["status"] = "Tercapai" if data["terkumpul"] >= data["target"] else "Berlangsung"

def format_progres(data):
    return f"{rupiah(data['terkumpul'])}/{rupiah(data['target'])}"

def ambil_tabungan(username, kata_kunci="", urutan="Terbaru"):
    daftar = [(id_, d) for id_, d in tabungan.items()
              if d["pemilik"] == username and kata_kunci in d["nama"].lower()]
    kunci, terbalik = URUTAN[urutan]
    return sorted(daftar, key=lambda item: kunci(item[1]), reverse=terbalik)

def pilih_tabungan(daftar):
    pilihan = [(f"{d['nama']} ({d['status']})", id_) for id_, d in daftar]
    pilihan.append(("Kembali", None))

    jawaban = inquirer.prompt([inquirer.List("id", message="Pilih tabungan", choices=pilihan)])

    if jawaban is None:
        return None
    return jawaban["id"]

def tampilkan_tabel(daftar):
    tabel = PrettyTable(["No", "Nama", "Terkumpul/Target", "Status"])
    tabel.align["Nama"] = "l"
    tabel.align["Terkumpul/Target"] = "r"

    for no, (_, d) in enumerate(daftar, 1):
        tabel.add_row([no, d["nama"], format_progres(d), d["status"]])
    print(tabel)

def tampilkan_detail(id_):
    data = tabungan[id_]
    persen = min(data["terkumpul"] / data["target"] * 100, 100)

    print("==========================================")
    print(f"  {data['nama']}")
    print("==========================================")

    if data["status"] == "Berlangsung":
        print(f"Terkumpul      : {format_progres(data)} ({persen:.1f}%)")
        print(f"Status         :", (f"{fore(11)}{(f"{data['status']}")}{Style.reset}"))
        print(f"Tanggal dibuat : {data['tanggal_dibuat']}")
        print("\nRiwayat transaksi:")

    elif data["status"] == "Tercapai":
        print(f"Terkumpul      : {format_progres(data)} ({persen:.1f}%)")
        print(f"Status         :", (f"{fore(10)}{(f"{data['status']}")}{Style.reset}"))
        print(f"Tanggal dibuat : {data['tanggal_dibuat']}")
        print("\nRiwayat transaksi:")

    if not data["riwayat"]:
        print("Belum ada transaksi.")
        return

    tabel = PrettyTable(["Tanggal", "Jenis", "Jumlah", "Keterangan"])
    tabel.align["Jumlah"] = "r"
    tabel.align["Keterangan"] = "l"

    for r in data["riwayat"]:
        tanda = "+" if r["jenis"] == "setoran" else "-"
        tabel.add_row([r["tanggal"], r["jenis"], tanda + rupiah(r["jumlah"]), r["keterangan"]])
    print(tabel)

def buat_tabungan(username):
    clear_terminal()
    print("==========================================")
    print("               BUAT TABUNGAN              ")
    print("==========================================")

    try:
        nama = input_teks("Nama Tabungan: ")
        target = input_angka("Target (Angka): Rp")

    except ValueError as e:
        pesan_error(f"\nGagal membuat tabungan, {e}")

    except KeyboardInterrupt:
        pesan_error("\nPembuatan tabungan dibatalkan!")

    else:
        tabungan[buat_id()] = {"pemilik": username,
                               "nama": nama,
                               "target": target,
                               "terkumpul": 0,
                               "tanggal_dibuat": waktu_sekarang(),
                               "status": "Berlangsung",
                               "riwayat": []}
        pesan_sukses("\nTabungan berhasil ditambahkan!")

    finally:
        enter("Tekan Enter untuk kembali ke menu...")

def lihat_tabungan(username):
    if not ambil_tabungan(username):
        clear_terminal()
        pesan_error("Kamu belum punya tabungan!")
        enter()
        return

    kata_kunci, urutan = "", "Terbaru"

    while True:
        clear_terminal()
        daftar = ambil_tabungan(username, kata_kunci, urutan)

        print("====================================================================")
        print("                          DAFTAR TABUNGAN                           ")
        print("====================================================================")
        print(f"Pencarian: {kata_kunci or '-'} | Urutan: {urutan}\n")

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

            id_ = pilih_tabungan(daftar)
            if id_ is not None:
                clear_terminal()
                tampilkan_detail(id_)
                enter("Tekan Enter untuk kembali...")

        elif jawaban["aksi"] == " Cari nama":
            kata_kunci = input("\nKata kunci (kosongkan untuk semua): ").strip().lower()

        elif jawaban["aksi"] == " Urutkan":
            pilihan = inquirer.prompt([inquirer.List("urutan", message="Urutkan berdasarkan", choices=list(URUTAN))])
            if pilihan:
                urutan = pilihan["urutan"]

        elif jawaban["aksi"] == " Reset":
            kata_kunci, urutan = "", "Terbaru"

def transaksi(id_, jenis):
    data = tabungan[id_]
    clear_terminal()
    print("==========================================")
    print(f"        {jenis.upper()} - {data['nama']}")
    print("==========================================")
    print(f"Terkumpul: {format_progres(data)}\n")

    if jenis == "setoran" and data["status"] == "Tercapai":
        pesan_error("Target sudah tercapai, tidak bisa menyetor lagi!")
        enter("Tekan Enter untuk kembali ke menu...")
        return

    try:
        jumlah = input_angka("Jumlah: Rp")

        if jenis == "penarikan" and jumlah > data["terkumpul"]:
            raise ValueError("saldo tidak cukup!")

        keterangan = input_teks_opsional("Keterangan (opsional, Enter untuk lewati): ")

    except ValueError as e:
        pesan_error(f"\nGagal melakukan {jenis}, {e}")

    except KeyboardInterrupt:
        pesan_error(f"\n{jenis.capitalize()} dibatalkan!")

    else:
        data["terkumpul"] += jumlah if jenis == "setoran" else -jumlah
        data["riwayat"].append({"tanggal": waktu_sekarang(),
                                "jenis": jenis,
                                "jumlah": jumlah,
                                "keterangan": keterangan})
        perbarui_status(data)
        pesan_sukses(f"\n{jenis.capitalize()} berhasil!")

    finally:
        enter("Tekan Enter untuk kembali ke menu...")

def hapus_tabungan(id_):
    clear_terminal()
    konfirmasi = inquirer.prompt([inquirer.Confirm("ya",
                                                   message=f"Yakin hapus {tabungan[id_]['nama']}?",
                                                   default=False)])

    if konfirmasi and konfirmasi["ya"]:
        del tabungan[id_]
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

    id_ = pilih_tabungan(daftar)

    if id_ is None:
        return

    clear_terminal()
    data = tabungan[id_]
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
        transaksi(id_, "setoran")

    elif jawaban["aksi"] == " Tarik":
        transaksi(id_, "penarikan")

    elif jawaban["aksi"] == " Hapus tabungan":
        hapus_tabungan(id_)