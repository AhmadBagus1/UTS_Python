def hitung_ongkir(berat_kg, kota, asuransi=False):
    """
    Menghitung total ongkir berdasarkan kota tujuan, berat, dan opsi asuransi.
    """
    tarif_dasar = {
        "Jakarta": 10000,
        "Bandung": 12000,
        "Surabaya": 15000,
        "Yogyakarta": 13000
    }

    if kota not in tarif_dasar:
        return "Kota tidak tersedia"

    total = tarif_dasar[kota] + (2000 * berat_kg)
    if asuransi:
        total += 3000

    return total


print(hitung_ongkir(2, "Jakarta"))
print(hitung_ongkir(3, "Surabaya", asuransi=False))
print(hitung_ongkir(2, "Depok"))
