from tipe_kamar import view as tipe_kamar
from kamar import view as kamar
from tamu import view as tamu
from kategori_layanan import view as kategori_layanan

MENU = {
    "1": ("Kelola Tipe Kamar", tipe_kamar.menu),
    "2": ("Kelola Kamar", kamar.menu),
    "3": ("Kelola Tamu", tamu.menu),
    "4": ("Kelola Kategori Layanan", kategori_layanan.menu),
}


def tampilkan_menu_utama():
    while True:
        print("\n" + "=" * 44)
        print("GRIYA NUSANTARA HOTEL".center(44))
        print("=" * 44)
        for nomor, (nama, _) in MENU.items():
            print(f"{nomor}. {nama}")
        print("0. Keluar")
        print("-" * 44)

        try:
            pilihan = input("Masukkan pilihan Anda: ").strip()

            if pilihan == "0":
                print("Terima kasih.")
                break
            if pilihan in MENU:
                MENU[pilihan][1]()
            else:
                print("Pilihan tidak tersedia.")
        except KeyboardInterrupt:
            print("\nProgram dihentikan. Terima kasih.")
            break
        except Exception as error:
            print(f"Terjadi kesalahan: {error}")