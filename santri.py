from izin import daftar_izin

def ajukan_izin():
    print("\n=== MENU SANTRI ===")

    nama = input("Nama santri: ")
    alasan = input("Alasan izin: ")
    tanggal = input("Tanggal izin: ")
    jam_keluar = input("Jam keluar: ")

    izin = {
        "nama": nama,
        "alasan": alasan,
        "tanggal": tanggal,
        "jam_keluar": jam_keluar,
        "status": "menunggu"
    }

    daftar_izin.append(izin)

    print("\nPengajuan izin berhasil dikirim")
    print("Status: Menunggu persetujuan musyrif")