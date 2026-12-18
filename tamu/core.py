from utils import muat, simpan, id_baru, cari, dipakai

NAMA = "tamu"


def semua():
    return muat(NAMA)


def ambil(id_tamu):
    return cari(semua(), id_tamu)


def validasi(data, nik, email, id_sendiri=None):
    if not (nik.isdigit() and len(nik) == 16):
        raise ValueError("NIK harus 16 digit angka.")
    if any(t["nik"] == nik and t["id"] != id_sendiri for t in data):
        raise ValueError("NIK sudah terdaftar.")
    if "@" not in email:
        raise ValueError("Email tidak valid.")


def tambah(nama, nik, no_hp, email):
    data = semua()
    validasi(data, nik, email)
    data.append({"id": id_baru(data), "nama_tamu": nama, "nik": nik, "no_hp": no_hp, "email": email})
    simpan(NAMA, data)


def ubah(id_tamu, nama, nik, no_hp, email):
    data = semua()
    item = cari(data, id_tamu)
    validasi(data, nik, email, id_tamu)
    item.update(nama_tamu=nama, nik=nik, no_hp=no_hp, email=email)
    simpan(NAMA, data)


def hapus(id_tamu):
    data = semua()
    item = cari(data, id_tamu)
    if dipakai("reservasi", "id_tamu", id_tamu):
        raise ValueError("Tamu punya riwayat reservasi, tidak bisa dihapus.")
    data.remove(item)
    simpan(NAMA, data)