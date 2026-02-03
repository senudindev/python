import requests
import xml.etree.ElementTree as ET
from datetime import datetime

# Daftar file XML BMKG berdasarkan provinsi
KOTA_URL = {
    "Jakarta": "https://data.bmkg.go.id/DataMKG/MEWS/DigitalForecast/DigitalForecast-Jakarta.xml",
    "JawaBarat": "https://data.bmkg.go.id/DataMKG/MEWS/DigitalForecast/DigitalForecast-JawaBarat.xml",
    "Banten": "https://data.bmkg.go.id/DataMKG/MEWS/DigitalForecast/DigitalForecast-Banten.xml",
    "JawaTimur": "https://data.bmkg.go.id/DataMKG/MEWS/DigitalForecast/DigitalForecast-JawaTimur.xml",
}

# Kode cuaca BMKG
KODE_CUACA = {
    "0": "Cerah",
    "1": "Cerah Berawan",
    "2": "Cerah Berawan",
    "3": "Berawan",
    "4": "Berawan Tebal",
    "5": "Udara Kabur",
    "10": "Asap",
    "45": "Kabut",
    "60": "Hujan Ringan",
    "61": "Hujan Sedang",
    "63": "Hujan Lebat",
    "80": "Hujan Lokal",
    "95": "Hujan Petir",
}


def pilih_kota():
    print("\n=== PILIH KOTA / PROVINSI ===")
    for i, kota in enumerate(KOTA_URL.keys(), start=1):
        print(f"{i}. {kota}")
    pilihan = int(input("Masukkan nomor kota: ")) - 1
    return list(KOTA_URL.keys())[pilihan]


def ambil_data_xml(url):
    print("\n⏳ Mengunduh data dari BMKG...")
    res = requests.get(url)
    if res.status_code != 200:
        print("❌ Gagal mengambil data cuaca!")
        print("Kode status:", res.status_code)
        return None

    # Cek apakah data valid XML
    content = res.text.strip()
    if not content.startswith("<?xml"):
        print("❌ Data bukan format XML. Kemungkinan URL salah atau BMKG error.")
        print("Cuplikan respon dari server:\n")
        print(content[:500])  # tampilkan 500 karakter pertama
        return None

    return ET.fromstring(res.content)


def pilih_area(root):
    area_list = root.findall(".//area")
    print("\n=== PILIH DESA / KECAMATAN ===")
    for i, area in enumerate(area_list[:20], start=1):  # tampilkan 20 pertama
        print(f"{i}. {area.attrib['description']}")
    pilihan = int(input("Masukkan nomor desa: ")) - 1
    return area_list[pilihan]


def tampilkan_prakiraan(area):
    nama = area.attrib["description"]
    print(f"\n📍 Prakiraan Cuaca 24 Jam untuk {nama}")
    print("=" * 55)

    weather = area.find(".//parameter[@id='weather']")
    temp = area.find(".//parameter[@id='t']")

    if weather is None or temp is None:
        print("❌ Data cuaca tidak ditemukan.")
        return

    times_weather = weather.findall(".//timerange")
    times_temp = temp.findall(".//timerange")

    for i in range(min(8, len(times_weather))):  # 8 x 3 jam = 24 jam
        tgl = times_weather[i].attrib["datetime"]
        waktu = datetime.strptime(tgl, "%Y%m%d%H%M")
        kode = times_weather[i].find("value").text
        suhu = times_temp[i].find("value").text
        kondisi = KODE_CUACA.get(kode, "Tidak Diketahui")
        print(f"{waktu.strftime('%H:%M %d-%m-%Y')} | {kondisi:15} | {suhu}°C")


def main():
    kota = pilih_kota()
    url = KOTA_URL[kota]
    root = ambil_data_xml(url)
    if not root:
        return
    area = pilih_area(root)
    tampilkan_prakiraan(area)


if __name__ == "__main__":
    main()
