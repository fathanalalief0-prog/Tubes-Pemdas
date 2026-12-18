from utils import cetak_tabel, input_teks, input_angka, jalankan_menu, konfirmasi
from tamu import core


def tampilkan():
    try:
        cetak_tabel(
            ["ID", "Nama", "NIK", "No HP", "Email"],
            [
                [t["id"], t["nama_tamu"], t["nik"], t["no_hp"], t["email"]]
                for t in core.semua()
            ],
        )
    except (ValueError, OSError) as error:
        print(f"Gagal menampilkan data: {error}")


def tambah():
    try:
        core.tambah(
            input_teks("Nama  : "),
            input_teks("NIK   : "),
            input_teks("No HP : "),
            input_teks("Email : "),
        )
        print("Data tersimpan.")
    except (ValueError, OSError) as error:
        print(f"Gagal menambah data: {error}")


def ubah():
    try:
        lama = core.ambil(input_angka("ID yang diubah: "))
        print("Tekan Enter jika tidak ingin mengubah.")
        core.ubah(
            lama["id"],
            input_teks("Nama  : ", lama["nama_tamu"]),
            input_teks("NIK   : ", lama["nik"]),
            input_teks("No HP : ", lama["no_hp"]),
            input_teks("Email : ", lama["email"]),
        )
        print("Data diubah.")
    except KeyError as error:
        print(f"Gagal mengubah data: {error.args[0]}")
    except (ValueError, OSError) as error:
        print(f"Gagal mengubah data: {error}")


def hapus():
    try:
        id_tamu = input_angka("ID yang dihapus: ")
        if konfirmasi("1. Hapus  0. Batal : "):
            core.hapus(id_tamu)
            print("Data dihapus.")
    except KeyError as error:
        print(f"Gagal menghapus data: {error.args[0]}")
    except (ValueError, OSError) as error:
        print(f"Gagal menghapus data: {error}")


def menu():
    jalankan_menu(
        "KELOLA TAMU",
        tampilkan,
        [("Tambah", tambah), ("Ubah", ubah), ("Hapus", hapus)],
    )