from utils import cetak_tabel, input_teks, input_angka, jalankan_menu, konfirmasi
from kategori_layanan import core


def tampilkan():
    cetak_tabel(["ID", "Kategori"], [[k["id"], k["nama_kategori"]] for k in core.semua()])


def tambah():
    core.tambah(input_teks("Nama kategori : "))
    print("Data tersimpan.")


def ubah():
    lama = core.ambil(input_angka("ID yang diubah: "))
    core.ubah(lama["id"], input_teks("Nama baru : ", lama["nama_kategori"]))
    print("Data diubah.")


def hapus():
    id_kategori = input_angka("ID yang dihapus: ")
    if konfirmasi("1. Hapus  0. Batal : "):
        core.hapus(id_kategori)
        print("Data dihapus.")


def menu():
    jalankan_menu("KELOLA KATEGORI LAYANAN", tampilkan,
                  [("Tambah", tambah), ("Ubah", ubah), ("Hapus", hapus)])