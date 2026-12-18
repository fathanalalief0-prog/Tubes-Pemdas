from utils import cetak_tabel, input_angka, jalankan_menu, konfirmasi
from kamar import core
from tipe_kamar import core as tipe_kamar, view as tipe_view


def tampilkan():
    try:
        cetak_tabel(
            ["ID", "No", "Tipe", "Lantai", "Status"],
            [
                [
                    k["id"],
                    k["nomor_kamar"],
                    tipe_kamar.ambil(k["id_tipe"])["nama_tipe"],
                    k["lantai"],
                    core.status_kamar(k["id"]),
                ]
                for k in core.semua()
            ],
        )
    except KeyError as error:
        print(f"Gagal menampilkan data: {error.args[0]}")
    except (ValueError, OSError) as error:
        print(f"Gagal menampilkan data: {error}")


def tambah():
    try:
        tipe_view.tampilkan()
        core.tambah(
            input_angka("ID tipe     : "),
            input_angka("Nomor kamar : "),
            input_angka("Lantai      : "),
        )
        print("Data tersimpan.")
    except KeyError as error:
        print(f"Gagal menambah data: {error.args[0]}")
    except (ValueError, OSError) as error:
        print(f"Gagal menambah data: {error}")


def ubah():
    try:
        lama = core.ambil(input_angka("ID kamar yang diubah: "))
        tipe_view.tampilkan()
        print("Tekan Enter jika tidak ingin mengubah.")
        core.ubah(
            lama["id"],
            input_angka("ID tipe     : ", lama["id_tipe"]),
            input_angka("Nomor kamar : ", lama["nomor_kamar"]),
            input_angka("Lantai      : ", lama["lantai"]),
        )
        print("Data diubah.")
    except KeyError as error:
        print(f"Gagal mengubah data: {error.args[0]}")
    except (ValueError, OSError) as error:
        print(f"Gagal mengubah data: {error}")


def hapus():
    try:
        id_kamar = input_angka("ID kamar yang dihapus: ")
        if konfirmasi("1. Hapus  0. Batal : "):
            core.hapus(id_kamar)
            print("Data dihapus.")
    except KeyError as error:
        print(f"Gagal menghapus data: {error.args[0]}")
    except (ValueError, OSError) as error:
        print(f"Gagal menghapus data: {error}")


def menu():
    jalankan_menu(
        "KELOLA KAMAR",
        tampilkan,
        [("Tambah", tambah), ("Ubah", ubah), ("Hapus", hapus)],
    )