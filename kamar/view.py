from utils import cetak_tabel, input_angka, jalankan_menu, konfirmasi
from kamar import core
from tipe_kamar import core as tipe_kamar, view as tipe_view


def tampilkan():
    cetak_tabel(["ID", "No", "Tipe", "Lantai", "Status"],
                [[k["id"], k["nomor_kamar"], tipe_kamar.ambil(k["id_tipe"])["nama_tipe"],
                  k["lantai"], core.status_kamar(k["id"])] for k in core.semua()])


def tambah():
    tipe_view.tampilkan()
    core.tambah(input_angka("ID tipe     : "), input_angka("Nomor kamar : "),
                input_angka("Lantai      : "))
    print("Data tersimpan.")


def ubah():
    lama = core.ambil(input_angka("ID kamar yang diubah: "))
    tipe_view.tampilkan()
    print("Tekan Enter jika tidak ingin mengubah.")
    core.ubah(lama["id"], input_angka("ID tipe     : ", lama["id_tipe"]),
              input_angka("Nomor kamar : ", lama["nomor_kamar"]),
              input_angka("Lantai      : ", lama["lantai"]))
    print("Data diubah.")


def hapus():
    id_kamar = input_angka("ID kamar yang dihapus: ")
    if konfirmasi("1. Hapus  0. Batal : "):
        core.hapus(id_kamar)
        print("Data dihapus.")


def menu():
    jalankan_menu("KELOLA KAMAR", tampilkan,
                  [("Tambah", tambah), ("Ubah", ubah), ("Hapus", hapus)])
