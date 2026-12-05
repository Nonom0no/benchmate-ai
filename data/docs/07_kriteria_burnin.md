# SOP-QC-01: Kriteria Lulus Burn-in

Burn-in adalah gerbang wajib sebelum build masuk tahap QC. Dokumen ini menjadi acuan satu-satunya untuk menyatakan build lulus atau gagal burn-in.

## Prosedur
- Jalankan memtest RAM satu pass penuh sebelum burn-in.
- Burn-in memakai beban CPU dan GPU bersamaan selama 120 menit.
- Telemetri dicatat setiap 5 menit: suhu CPU, suhu GPU, daya sistem, RPM kipas CPU, dan status throttling.
- Suhu ruang bench selama burn-in tidak boleh di atas 30 derajat Celsius. Bila di atas itu, hasil burn-in dianggap tidak valid dan harus diulang di kondisi yang sesuai.

## Kriteria suhu CPU
- Suhu maksimum 88 derajat Celsius atau lebih rendah: lulus.
- Suhu maksimum 89 sampai 94 derajat Celsius: perlu investigasi (cek pemasangan cooler, thermal paste, kabel dan kurva kipas), lalu burn-in diulang.
- Suhu 95 derajat Celsius atau lebih: gagal, dan burn-in dihentikan segera.

## Kriteria suhu GPU
- Suhu maksimum 83 derajat Celsius atau lebih rendah: lulus.
- Suhu maksimum 84 sampai 89 derajat Celsius: perlu investigasi (cek airflow casing, jumlah kipas, kurva kipas GPU), lalu burn-in diulang.
- Suhu 90 derajat Celsius atau lebih: gagal. Pada suhu 95 derajat Celsius atau lebih burn-in dihentikan segera.

## Kriteria throttling, RAM, dan kipas
- Thermal throttling tidak boleh terjadi. Satu kali throttling terdeteksi membuat run tersebut gagal.
- Jumlah error RAM harus 0. Error RAM berapa pun membuat build gagal; ganti modul RAM lalu ulangi memtest dan burn-in.
- RPM kipas CPU saat beban (setelah menit ke-15) sebaiknya minimal 900 RPM. Di bawah itu, periksa kabel kipas di header CPU_FAN, kurva kipas, dan kondisi kipas.

## Kriteria daya
Daya puncak sistem tidak boleh melebihi 85% kapasitas PSU, sesuai SOP-PWR-01. Bila melebihi, build gagal pada kriteria daya dan PSU harus dinaikkan.

## Run yang masih berjalan
Run dengan status berjalan belum boleh dinyatakan lulus sebelum 120 menit selesai. Namun bila nilai sudah melewati batas gagal pada salah satu kriteria, run dihentikan dan dinyatakan gagal tanpa menunggu selesai. Bila nilai berada di rentang investigasi, lanjutkan run sampai selesai sambil memantau, lalu putuskan.

## Re-run dan eskalasi
Setelah perbaikan, burn-in diulang dari awal. Satu build maksimal mendapat 2 kali re-run. Bila masih gagal, eskalasi ke supervisor. Semua hasil dan perbaikan dicatat pada catatan teknisi.
