from utils import muat, simpan, id_baru, cari, dipakai
from tipe_kamar import core as tipe_kamar

NAMA = "kamar"


def semua():
    return muat(NAMA)


def ambil(id_kamar):
    return cari(semua(), id_kamar)


def status_kamar(id_kamar):
    """Status dihitung dari reservasi, sama seperti rumus di spreadsheet."""
    status = {r["status"] for r in muat("reservasi") if r["id_kamar"] == id_kamar}
    if "Check-In" in status:
        return "Terisi"
    if "Dipesan" in status:
        return "Dipesan"
    return "Tersedia"


def cek_nomor(data, nomor, id_sendiri=None):
    if any(k["nomor_kamar"] == nomor and k["id"] != id_sendiri for k in data):
        raise ValueError("Nomor kamar sudah dipakai.")


def tambah(id_tipe, nomor, lantai):
    tipe_kamar.ambil(id_tipe)
    data = semua()
    cek_nomor(data, nomor)
    data.append({"id": id_baru(data), "id_tipe": id_tipe, "nomor_kamar": nomor, "lantai": lantai})
    simpan(NAMA, data)


def ubah(id_kamar, id_tipe, nomor, lantai):
    tipe_kamar.ambil(id_tipe)
    data = semua()
    item = cari(data, id_kamar)
    cek_nomor(data, nomor, id_kamar)
    if id_tipe != item["id_tipe"] and dipakai('reservasi', 'id_kamar', id_kamar):
        raise ValueError("Tipe kamar yang punya riwayat reservasi tidak boleh diganti.")
    item.update(id_tipe=id_tipe, nomor_kamar=nomor, lantai=lantai)
    simpan(NAMA, data)


def hapus(id_kamar):
    data = semua()
    item = cari(data, id_kamar)
    if dipakai("reservasi", "id_kamar", id_kamar):
        raise ValueError("Kamar punya riwayat reservasi, tidak bisa dihapus.")
    data.remove(item)
    simpan(NAMA, data)