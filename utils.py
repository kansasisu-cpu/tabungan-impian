import os
import re
from colored import fore, Style

def clear_terminal():
    os.system("cls" if os.name == "nt" else "clear")

def input_teks(pesan):
    teks = input(pesan).strip()

    if teks == "":
        raise ValueError("Input tidak boleh kosong!")
    return teks

def input_teks_opsional(pesan, default="-"):
    teks = input(pesan).strip()
    return teks if teks else default

def input_angka(pesan):
    teks = input_teks(pesan)

    # Terima "50000000" atau "50.000.000"
    if not re.fullmatch(r"\d+|\d{1,3}(\.\d{3})+", teks):
        raise ValueError("Input harus berupa angka (contoh: 50000000 atau 50.000.000)!")

    angka = int(teks.replace(".", ""))
    if angka <= 0:
        raise ValueError("Angka harus lebih dari 0!")
    return angka

def rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")

def enter(pesan="Tekan Enter untuk kembali..."):
    input("\n" + pesan)

def pesan_error(teks):
    print(f"{fore(124)}{teks}{Style.reset}")

def pesan_sukses(teks):
    print(f"{fore(29)}{teks}{Style.reset}")