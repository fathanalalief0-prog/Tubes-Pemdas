import json
from datetime import datetime
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
FORMAT_TANGGAL = "%d/%m/%Y"
FORMAT_WAKTU = "%d/%m/%Y %H:%M"


def muat(nama):
    try:
        with open(DATA_DIR / f"{nama}.json", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        raise ValueError(f"File {nama}.json rusak, periksa isinya.")


def simpan(nama, data):
    DATA_DIR.mkdir(exist_ok=True)
    with open(DATA_DIR / f"{nama}.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def id_baru(data):
    return max((item["id"] for item in data), default=0) + 1


def cari(data, id_dicari):
    for item in data:
        if item["id"] == id_dicari:
            return item
    raise KeyError(f"ID {id_dicari} tidak ditemukan.")


def dipakai(nama, kolom, nilai):
    return any(item[kolom] == nilai for item in muat(nama))


def input_teks(pesan, lama=None):
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        if lama is not None:
            return lama
        print("Input tidak boleh kosong.")


def input_angka(pesan, lama=None, minimal=1):
    while True:
        teks = input(pesan).strip()
        if not teks and lama is not None:
            return lama
        try:
            angka = int(teks)
            if angka < minimal:
                raise ValueError
            return angka
        except ValueError:
            print(f"Masukkan bilangan bulat minimal {minimal}.")


def input_tanggal(pesan):
    while True:
        teks = input(pesan).strip()
        try:
            return datetime.strptime(teks, FORMAT_TANGGAL).date()
        except ValueError:
            print("Format tanggal harus dd/mm/yyyy.")


def ke_tanggal(teks):
    return datetime.strptime(teks, FORMAT_TANGGAL).date()


def konfirmasi(pesan="1. Simpan  0. Batal : "):
    return input(pesan).strip() == "1"


def rupiah(nilai):
    return "Rp" + f"{nilai:,}".replace(",", ".")


def cetak_tabel(judul_kolom, baris):
    if not baris:
        print("(belum ada data)")
        return
    lebar = [max(len(str(x)) for x in kolom) for kolom in zip(judul_kolom, *baris)]
    for row in [judul_kolom] + baris:
        print("  ".join(str(x).ljust(w) for x, w in zip(row, lebar)))


def jalankan_menu(judul, tampilkan, aksi):
    """aksi = list berisi tuple (label, fungsi)."""
    while True:
        print("\n" + "=" * 44)
        print(judul.center(44))
        print("=" * 44)
        try:
            tampilkan()
            print()
            for nomor, (label, _) in enumerate(aksi, start=1):
                print(f"{nomor}. {label}")
            print("0. Kembali")
            print("-" * 44)
            pilihan = input("Masukkan pilihan Anda: ").strip()
            if pilihan == "0":
                return
            if not pilihan.isdigit() or not 1 <= int(pilihan) <= len(aksi):
                print("Pilihan tidak tersedia.")
                continue
            aksi[int(pilihan) - 1][1]()
        except KeyError as error:
            print("Gagal:", error.args[0])
        except ValueError as error:
            print("Gagal:", error)
        except OSError as error:
            print("Gagal membaca/menyimpan file:", error)
            return