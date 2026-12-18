from utils import cetak_tabel, input_teks, input_angka, jalankan_menu, konfirmasi
from kategori_layanan import core


def tampilkan():
    try:
        cetak_tabel(
            ["ID", "Kategori"],
            [[k["id"], k["nama_kategori"]] for k in core.semua()],
        )
    except (ValueError, OSError) as error:
        print(f"Gagal menampilkan data: {error}")


def tambah():
    try:
        core.tambah(input_teks("Nama kategori : "))
        print("Data tersimpan.")
    except (ValueError, OSError) as error:
        print(f"Gagal menambah data: {error}")


def ubah():
    try:
        lama = core.ambil(input_angka("ID yang diubah: "))
        core.ubah(lama["id"], input_teks("Nama baru : ", lama["nama_kategori"]))
        print("Data diubah.")
    except KeyError as error:
        print(f"Gagal mengubah data: {error.args[0]}")
    except (ValueError, OSError) as error:
        print(f"Gagal mengubah data: {error}")


def hapus():
    try:
        id_kategori = input_angka("ID yang dihapus: ")
        if konfirmasi("1. Hapus  0. Batal : "):
            core.hapus(id_kategori)
            print("Data dihapus.")
    except KeyError as error:
        print(f"Gagal menghapus data: {error.args[0]}")
    except (ValueError, OSError) as error:
        print(f"Gagal menghapus data: {error}")


def menu():
    jalankan_menu(
        "KELOLA KATEGORI LAYANAN",
        tampilkan,
        [("Tambah", tambah), ("Ubah", ubah), ("Hapus", hapus)],
    )