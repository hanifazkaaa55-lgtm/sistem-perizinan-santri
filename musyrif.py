from izin import daftar_izin

def review_izin():
    print("\n=== MENU MUSYRIF ===")

    if len(daftar_izin) == 0:
        print("Belum ada pengajuan izin")
        return

    print("\nDaftar Pengajuan Izin:")
    for i, izin in enumerate(daftar_izin):
        print(f"{i+1}. {izin['nama']} | {izin['alasan']} | {izin['status']}")

    pilih = int(input("\nPilih nomor izin yang mau direview: ")) - 1

    if pilih < 0 or pilih >= len(daftar_izin):
        print("Pilihan tidak valid")
        return

    keputusan = input("Setujui izin? (ya/tidak): ").lower()

    if keputusan == "ya":
        daftar_izin[pilih]["status"] = "disetujui"
        print("Izin disetujui")
    elif keputusan == "tidak":
        daftar_izin[pilih]["status"] = "ditolak"
        print("Izin ditolak")
    else:
        print("Input tidak valid")