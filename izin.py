class Izin:
    def __init__(self, nama, kebutuhan, tanggal, jam_keluar):
        self.nama = nama
        self.kebutuhan = kebutuhan
        self.tanggal = tanggal
        self.jam_keluar = jam_keluar
        self.status = "menunggu"

    def setujui(self):
        self.status = "disetujui"

    def tolak(self):
        self.status = "ditolak"

    def info(self):
        return f"{self.nama} | {self.kebutuhan} | {self.status}"


class Santri:
    def ajukan_izin(self, daftar_izin):
        print("\n=== MENU SANTRI ===")
        nama = input("Nama santri: ")
        kebutuhan = input("Kebutuhan izin: ")
        tanggal = input("Tanggal izin: ")
        jam_keluar = input("Jam keluar: ")

        izin_baru = Izin(nama, kebutuhan, tanggal, jam_keluar)
        daftar_izin.append(izin_baru)

        print("Izin berhasil diajukan (status: menunggu)")


class Musyrif:
    def review_izin(self, daftar_izin):
        print("\n=== MENU MUSYRIF ===")

        if not daftar_izin:
            print("Belum ada pengajuan izin")
            return

        for i, izin in enumerate(daftar_izin):
            print(f"{i+1}. {izin.info()}")

        pilih = int(input("Pilih nomor izin: ")) - 1
        if pilih < 0 or pilih >= len(daftar_izin):
            print("Pilihan tidak valid")
            return

        keputusan = input("Setujui izin? (ya di izinkan/tidak di izinkan): ").lower()
        if keputusan == "y":
            daftar_izin[pilih].setujui()
            print("Izin disetujui")
        else:
            daftar_izin[pilih].tolak()
            print("Izin ditolak")