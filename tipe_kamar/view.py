from utils import cetak_tabel, input_teks, input_angka, jalankan_menu, konfirmasi, rupiah
from tipe_kamar import core


def tampilkan():
    cetak_tabel(["ID", "Tipe", "Harga/Malam", "Kapasitas", "Deskripsi"],
                [[t["id"], t["nama_tipe"], rupiah(t["harga_per_malam"]), t["kapasitas"], t["deskripsi"]]
                 for t in core.semua()])


def tambah():
    core.tambah(input_teks("Nama tipe   : "), input_angka("Harga/malam : "),
                input_angka("Kapasitas   : "), input_teks("Deskripsi   : "))
    print("Data tersimpan.")


def ubah():
    lama = core.ambil(input_angka("ID yang diubah: "))
    print("Tekan Enter jika tidak ingin mengubah.")
    core.ubah(lama["id"],
              nama_tipe=input_teks("Nama tipe   : ", lama["nama_tipe"]),
              harga_per_malam=input_angka("Harga/malam : ", lama["harga_per_malam"]),
              kapasitas=input_angka("Kapasitas   : ", lama["kapasitas"]),
              deskripsi=input_teks("Deskripsi   : ", lama["deskripsi"]))
    print("Data diubah.")


def hapus():
    id_tipe = input_angka("ID yang dihapus: ")
    if konfirmasi("1. Hapus  0. Batal : "):
        core.hapus(id_tipe)
        print("Data dihapus.")


def menu():
    jalankan_menu("KELOLA TIPE KAMAR", tampilkan,
                  [("Tambah", tambah), ("Ubah", ubah), ("Hapus", hapus)])