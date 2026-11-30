from data import data_akun
from utils import input_teks, clear_terminal, enter, pesan_error, pesan_sukses

def register():
    clear_terminal()
    try:
        print("=============== REGISTER ===============")
        username_baru = input_teks("Masukkan username baru: ").lower()
        password_baru = input_teks("Masukkan password baru: ")
        print("========================================")

        if username_baru in data_akun:
            raise ValueError("Username sudah terpakai!")

    except KeyboardInterrupt:
        pesan_error("\nTerjadi error interupsi melalui keyboard!")

    except ValueError as e:
        pesan_error(f"\n{e}")

    else:
        data_akun[username_baru] = {"password": password_baru}
        pesan_sukses("\nRegistrasi berhasil! Silakan login.")

    finally:
        enter("Tekan Enter untuk kembali ke menu awal...")


def login():
    clear_terminal()
    try:
        print("=============== LOGIN ===============")
        username = input_teks("Masukkan username: ").lower()
        password = input_teks("Masukkan password: ")
        print("=====================================")

        akun = data_akun[username]

        if akun["password"] != password:
            raise ValueError("Password salah! Silahkan login ulang.")

    except KeyError:
        pesan_error("\nAkun tidak terdaftar! Silahkan register.")
        enter("Tekan Enter untuk kembali ke menu utama...")
        return None

    except ValueError as e:
        pesan_error(f"\n{e}")
        enter("Tekan Enter untuk kembali ke menu utama...")
        return None

    except KeyboardInterrupt:
        pesan_error("\nTerjadi error interupsi melalui keyboard!")
        enter("Tekan Enter untuk kembali ke menu utama...")
        return None

    return username