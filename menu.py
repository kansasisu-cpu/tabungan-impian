import inquirer
from utils import clear_terminal, enter, pesan_sukses, pesan_error

# def menu(username):
#     while True:
#         clear_terminal
#         print(f"Selamat datang {username}!")
#         print("================================")
#         print("         MENU PENGGUNA          ")
#         print("================================")
#         pertanyaan = [inquirer.list("pilihan",
#                                     message="Pilih Menu",
#                                     choices=[" Buat tabungan", " Lihat tabungan", " Kelola tabungan", " Logout"])]

#         jawaban = inquirer.prompt(pertanyaan)

#         if jawaban["pilihan"] == " Buat tabungan":
#             buat_tabungan()

#         elif jawaban["pilihan"] == " Lihat tabungan":
#             lihat_tabungan()

#         elif jawaban["pilihan"] == " Kelola tabungan":
#             kelola_tabungan()

#         elif pertanyaan["pilihan"] == " Logout":
#             clear_terminal
#             pesan_sukses("Logout berhasil!")
#             enter("Tekan Enter untuk melanjutkan...")
#             break

#         elif jawaban is None:
#             pesan_error("Error interupsi keyboard!")

        