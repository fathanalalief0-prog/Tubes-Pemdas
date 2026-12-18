from utils import cetak_tabel, input_teks, input_angka, jalankan_menu, konfirmasi
from tamu import core


def tampilkan():
    cetak_tabel(["ID", "Nama", "NIK", "No HP", "Email"],
                [[t["id"], t["nama_tamu"], t["nik"], t["no_hp"], t["email"]] for t in core.semua()])


def tambah():
    core.tambah(input_teks("Nama  : "), input_teks("NIK   : "),
                input_teks("No HP : "), input_teks("Email : "))
    print("Data tersimpan.")


def ubah():
    lama = core.ambil(input_angka("ID yang diubah: "))
    print("Tekan Enter jika tidak ingin mengubah.")
    core.ubah(lama["id"], input_teks("Nama  : ", lama["nama_tamu"]),
              input_teks("NIK   : ", lama["nik"]), input_teks("No HP : ", lama["no_hp"]),
              input_teks("Email : ", lama["email"]))
    print("Data diubah.")


def hapus():
    id_tamu = input_angka("ID yang dihapus: ")
    if konfirmasi("1. Hapus  0. Batal : "):
        core.hapus(id_tamu)
        print("Data dihapus.")


def menu():
    jalankan_menu("KELOLA TAMU", tampilkan,
                  [("Tambah", tambah), ("Ubah", ubah), ("Hapus", hapus)])