from utils import cetak_tabel, input_teks, input_angka, jalankan_menu, konfirmasi, rupiah
from tipe_kamar import core


def tampilkan():
    try:
        cetak_tabel(
            ["ID", "Tipe", "Harga/Malam", "Kapasitas", "Deskripsi"],
            [
                [t["id"], t["nama_tipe"], rupiah(t["harga_per_malam"]), t["kapasitas"], t["deskripsi"]]
                for t in core.semua()
            ],
        )
    except (ValueError, OSError) as error:
        print(f"Gagal menampilkan data: {error}")


def tambah():
    try:
        core.tambah(
            input_teks("Nama tipe   : "),
            input_angka("Harga/malam : "),
            input_angka("Kapasitas   : "),
            input_teks("Deskripsi   : "),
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
            nama_tipe=input_teks("Nama tipe   : ", lama["nama_tipe"]),
            harga_per_malam=input_angka("Harga/malam : ", lama["harga_per_malam"]),
            kapasitas=input_angka("Kapasitas   : ", lama["kapasitas"]),
            deskripsi=input_teks("Deskripsi   : ", lama["deskripsi"]),
        )
        print("Data diubah.")
    except KeyError as error:
        print(f"Gagal mengubah data: {error.args[0]}")
    except (ValueError, OSError) as error:
        print(f"Gagal mengubah data: {error}")


def hapus():
    try:
        id_tipe = input_angka("ID yang dihapus: ")
        if konfirmasi("1. Hapus  0. Batal : "):
            core.hapus(id_tipe)
            print("Data dihapus.")
    except KeyError as error:
        print(f"Gagal menghapus data: {error.args[0]}")
    except (ValueError, OSError) as error:
        print(f"Gagal menghapus data: {error}")


def menu():
    jalankan_menu(
        "KELOLA TIPE KAMAR",
        tampilkan,
        [("Tambah", tambah), ("Ubah", ubah), ("Hapus", hapus)],
    )