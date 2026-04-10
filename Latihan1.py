mahasiswa = {
    "10121001": "Asep",
    "10121002": "Budi",
    "10121003": "Cecep"
}

nilai = {
    "10121001": [50, 70, 40, 80],
    "10121002": [78, 78, 80, 65],
    "10121003": [57, 88, 67, 69]
}

mata_kuliah = ["MK1", "MK2", "MK3", "MK4"]

rata_per_mhs = {}

for nim in nilai:
    total = 0
    for n in nilai[nim]:
        total = total + n
    rata = total / len(nilai[nim])
    rata_per_mhs[nim] = rata

nim_terpintar = None
nilai_tertinggi = 0

for nim in rata_per_mhs:
    if rata_per_mhs[nim] > nilai_tertinggi:
        nilai_tertinggi = rata_per_mhs[nim]
        nim_terpintar = nim

nama_terpintar = mahasiswa[nim_terpintar]

jumlah_mhs = len(nilai)
rata_per_mk = []

for i in range(len(mata_kuliah)):
    total_mk = 0
    for nim in nilai:
        total_mk = total_mk + nilai[nim][i]
    rata_mk = total_mk / jumlah_mhs
    rata_per_mk.append(rata_mk)

index_terkecil = 0

for i in range(len(rata_per_mk)):
    if rata_per_mk[i] < rata_per_mk[index_terkecil]:
        index_terkecil = i

mk_terkecil = mata_kuliah[index_terkecil]
nilai_mk_terkecil = rata_per_mk[index_terkecil]

print("Mahasiswa Terpintar :", nama_terpintar, "(Nilai :" + str(round(nilai_tertinggi, 2)) + ")")
print("Mata Kuliah Nilai Terkecil :", mk_terkecil, "(Nilai :", round(nilai_mk_terkecil, 2), ")")