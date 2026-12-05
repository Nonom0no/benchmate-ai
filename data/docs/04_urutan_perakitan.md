# SOP-ASM-01: Urutan Perakitan PC

Urutan ini dipakai untuk semua build desktop di Benchmate Build Lab. Pastikan SOP-KOMP-01 sudah lolos dan wrist strap sudah terpasang sebelum mulai.

## Persiapan
Siapkan bench yang bersih, ESD mat, wrist strap, obeng magnetik, cable ties, dan semua komponen sesuai BOM. Periksa fisik tiap komponen: pin CPU atau socket tidak bengkok, slot RAM bersih, tidak ada bagian longgar di dalam kemasan.

## Tahap 1: Pemasangan di luar casing
Pasang CPU ke socket motherboard sambil mencocokkan tanda segitiga di sudut CPU dengan socket. Pasang RAM di slot yang disarankan manual motherboard untuk dual-channel, biasanya slot kedua dan keempat dari CPU. Pasang SSD NVMe di slot M.2 dan kencangkan dengan sekrup kecil. Pasang cooler sesuai SOP-THM-01.

## Tahap 2: Pemasangan di casing
Pasang standoff sesuai form factor motherboard, lalu pasang I/O shield. Letakkan motherboard dan kencangkan sekrup secara bertahap. Pasang PSU, lalu sambungkan kabel 24-pin, kabel CPU 8-pin, dan kabel kipas. Pasang GPU di slot PCIe teratas dan sambungkan kabel daya PCIe sesuai SOP-PWR-01.

## Tahap 3: Kabel dan front panel
Sambungkan kabel front panel (power switch, reset, LED), USB, dan audio. Rapikan kabel di belakang tray dengan cable ties agar tidak menghalangi airflow.

## Tahap 4: First boot
Nyalakan sistem dan masuk BIOS. Pastikan CPU, RAM, dan SSD terdeteksi dengan benar. Enable XMP atau EXPO, periksa kurva kipas, dan pastikan suhu CPU idle wajar. Jika ada masalah saat boot, ikuti SOP-TRB-01.

## Tahap 5: Instalasi software
Install sistem operasi, driver chipset, dan driver GPU. Install tools monitoring untuk burn-in. Setelah semua beres, ubah status build menjadi `burn_in` dan mulai burn-in sesuai SOP-QC-01.

## Pencatatan
Catat teknisi, bench, tanggal, dan kendala selama perakitan pada catatan build.
