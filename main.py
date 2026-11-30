import inquirer
from auth import register, login
from menu import menu
from utils import clear_terminal, pesan_sukses, pesan_error

def main():
    try:
        while True:
            clear_terminal()
            print("================================")
            print("         TABUNGAN IMPIAN        ")
            print("================================")
            pertanyaan = [inquirer.List("pilihan",
                                        message="Pilih menu",
                                        choices=[" Register", " Login", " Keluar"])]

            jawaban = inquirer.prompt(pertanyaan)

            if jawaban is None:
                raise KeyboardInterrupt

            elif jawaban["pilihan"] == " Register":
                register()

            elif jawaban["pilihan"] == " Login":
                username = login()
                if username:
                    menu(username)

            elif jawaban["pilihan"] == " Keluar":
                clear_terminal()
                pesan_sukses("Terima kasih telah menggunakan Tabungan Impian!")
                break

    except KeyboardInterrupt:
        pesan_error("\nTerjadi error interupsi melalui keyboard!")

if __name__ == "__main__":
    main()