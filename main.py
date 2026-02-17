from izin import Santri, Musyrif

daftar_izin = []
santri = Santri()
musyrif = Musyrif()


def login_user():
    print("\n=== LOGIN USER ===")
    print("1. Santri")
    print("2. Musyrif")
    print("0. Keluar")
    return input("Pilih role: ")


def main():
    print("=== SISTEM IZIN SANTRI ===")

    while True:
        role = login_user()

        if role == "1":
            santri.ajukan_izin(daftar_izin)

        elif role == "2":
            musyrif.review_izin(daftar_izin)

        elif role == "0":
            print("Program selesai. Terima kasih.")
            break

        else:
            print("Pilihan tidak valid")


main()