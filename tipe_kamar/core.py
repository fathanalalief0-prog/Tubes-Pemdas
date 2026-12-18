from utils import muat, simpan, id_baru, cari, dipakai

NAMA = "tipe_kamar"


def semua():
    return muat(NAMA)


def ambil(id_tipe):
    return cari(semua(), id_tipe)


def tambah(nama, harga, kapasitas, deskripsi):
    data = semua()
    data.append({"id": id_baru(data), "nama_tipe": nama, "harga_per_malam": harga,
                 "kapasitas": kapasitas, "deskripsi": deskripsi})
    simpan(NAMA, data)


def ubah(id_tipe, **perubahan):
    data = semua()
    cari(data, id_tipe).update(perubahan)
    simpan(NAMA, data)


def hapus(id_tipe):
    data = semua()
    item = cari(data, id_tipe)
    if dipakai("kamar", "id_tipe", id_tipe):
        raise ValueError("Tipe kamar masih dipakai oleh data kamar.")
    data.remove(item)
    simpan(NAMA, data)