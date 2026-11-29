import os
from colored import fore, Style

def clear_terminal():
    os.system("cls")

def input_teks(pesan):
    teks = input(pesan).strip()

    if teks == "":
        raise ValueError("Input tidak boleh kosong!")
    return teks

def enter(pesan="Tekan Enter untuk kembali..."):
    input("\n" + pesan)

def pesan_error(teks):
    print(f"{fore(124)}{teks}{Style.reset}")

def pesan_sukses(teks):
    print(f"{fore(29)}{teks}{Style.reset}")