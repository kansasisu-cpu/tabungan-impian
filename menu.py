import inquirer
from utils import clear_terminal, enter, pesan_sukses
from tabungan import buat_tabungan, lihat_tabungan, kelola_tabungan

def menu(username):
    while True:
        clear_terminal()
        pesan_sukses(f"Selamat datang {username}! (●'◡'●)")
        print("================================")
        print("         TABUNGAN IMPIAN        ")
        print("================================")
        pertanyaan = [inquirer.List("pilihan",
                                    message="Pilih Menu",
                                    choices=[" Buat tabungan", " Lihat tabungan", " Kelola tabungan", " Logout"])]

        jawaban = inquirer.prompt(pertanyaan)

        if jawaban is None or jawaban["pilihan"] == " Logout":
            clear_terminal()
            pesan_sukses("Logout berhasil!")
            enter("Tekan Enter untuk melanjutkan...")
            break

        elif jawaban["pilihan"] == " Buat tabungan":
            buat_tabungan(username)

        elif jawaban["pilihan"] == " Lihat tabungan":
            lihat_tabungan(username)

        elif jawaban["pilihan"] == " Kelola tabungan":
            kelola_tabungan(username)