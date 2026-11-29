from data import data_akun
from utils import input_teks, clear_terminal, enter, pesan_error, pesan_sukses

def register():
    clear_terminal()
    try:
        print("========= REGISTER =========")
        username_baru = input_teks("Masukkan username baru: ").lower()
        password_baru = input_teks("Masukkan password baru: ").lower()
        print("============================")

        if username_baru in data_akun:
            raise ValueError("\nUsername sudah terpakai!")

    except KeyboardInterrupt:
        pesan_error("\nTerjadi error interupsi melalui keyboard!")
        return

    except ValueError as e:
        pesan_error(f"{e}")
        return

    else:  
        data_akun[username_baru] = [password_baru]
        pesan_sukses("\nRegistrasi berhasil! Silakan login.")

    finally:
        enter("Tekan enter untuk kembali ke menu awal...")


def login():
    clear_terminal()
    try:
        print("========= LOGIN =========")
        username = input_teks("Masukkan username: ").lower()
        password = input_teks("Masukkan password: ").lower()
        print("=========================")

        if data_akun[username] != password:
            raise ValueError("Password salah! Silakan login ulang.")

    except KeyboardInterrupt:
        pesan_error("\nTerjadi error interupsi melalui keyboard!")
        return

    except KeyError:
        pesan_error("\nAkun tidak terdaftar! Silakan melakukan registrasi.")
        return

    except ValueError as e:
        pesan_error(f"{e}")
        return

    else:
        pesan_sukses(f"Login berhasil! Selamat datang, {username}.")
        enter("Tekan Enter untuk melanjutkan...")