from utils import muat, simpan, id_baru, cari, dipakai

NAMA = "kategori_layanan"


def semua():
    return muat(NAMA)


def ambil(id_kategori):
    return cari(semua(), id_kategori)


def cek_nama(data, nama, id_sendiri=None):
    if any(k["nama_kategori"].lower() == nama.lower() and k["id"] != id_sendiri for k in data):
        raise ValueError("Nama kategori sudah ada.")


def tambah(nama):
    data = semua()
    cek_nama(data, nama)
    data.append({"id": id_baru(data), "nama_kategori": nama})
    simpan(NAMA, data)


def ubah(id_kategori, nama):
    data = semua()
    item = cari(data, id_kategori)
    cek_nama(data, nama, id_kategori)
    item["nama_kategori"] = nama
    simpan(NAMA, data)


def hapus(id_kategori):
    data = semua()
    item = cari(data, id_kategori)
    if dipakai("layanan_tambahan", "id_kategori", id_kategori):
        raise ValueError("Kategori masih dipakai oleh layanan.")
    data.remove(item)
    simpan(NAMA, data)