persen_tunjangan = 0.2
persen_pajak = 0.15
nama_karyawan = input("masukan nama karyawan: ")
gaji_pokok = float(input("masukan gaji pokok "))

tunjangan = persen_tunjangan * gaji_pokok 
pajak = persen_pajak * (gaji_pokok + tunjangan)
gaji_bersih = gaji_pokok + tunjangan - pajak

print("\n=== HASIL PERHITUNGAN ===")
print("nama karyawan :", nama_karyawan)
print("gaji bersih :",  gaji_bersih)