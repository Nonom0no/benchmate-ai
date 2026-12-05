# SOP-TRB-01: Troubleshooting No-POST dan Masalah Boot

Panduan ini dipakai saat sistem menyala tetapi tidak menampilkan gambar atau berhenti sebelum masuk BIOS.

## Pemeriksaan dasar
Pastikan kabel listrik dan saklar PSU menyala. Periksa kabel 24-pin dan kabel CPU 8-pin sudah terpasang penuh. Pastikan kabel monitor tersambung ke GPU, bukan ke port motherboard, bila ada GPU terpasang. Kipas berputar tetapi layar kosong sering hanya karena kabel monitor salah port.

## Debug LED
Banyak motherboard memiliki empat LED diagnostik: CPU, DRAM, VGA, dan BOOT. LED yang menyala terus menunjukkan tahap di mana boot tertahan.
- LED DRAM menyala: reseat RAM, coba satu modul saja di slot yang disarankan manual, lalu coba modul lain.
- LED CPU menyala: periksa kabel CPU 8-pin, kemungkinan pin socket bengkok, dan kebutuhan BIOS update.
- LED VGA menyala: reseat GPU, periksa kabel daya PCIe, lalu coba port monitor lain.
- LED BOOT menyala: periksa SSD terdeteksi di BIOS dan media instalasi sistem operasi.

## First boot pada platform AM5
Pada platform AM5, first boot bisa memerlukan memory training yang lama. Layar bisa kosong sampai 5 sampai 10 menit dan LED DRAM menyala terus. Tunggu dulu sebelum menyimpulkan RAM bermasalah.

## Konfigurasi minimal
Bila masih gagal, rakit konfigurasi minimal di luar casing: motherboard, CPU, cooler, satu modul RAM, dan PSU, tanpa GPU bila CPU punya iGPU. Tambahkan komponen satu per satu sampai masalah muncul kembali.

## Clear CMOS dan BIOS
Lakukan clear CMOS dengan jumper atau melepas baterai CMOS selama beberapa menit. Bila motherboard mendukung BIOS Flashback, perbarui BIOS tanpa CPU terpasang untuk CPU generasi baru.

## Kode beep
Pola beep berbeda untuk setiap vendor BIOS. Jangan menebak artinya; rujuk manual motherboard yang bersangkutan.

## Eskalasi
Bila masalah belum selesai setelah semua langkah di atas, tandai komponen yang dicurigai sebagai kandidat DOA, simpan di rak karantina, dan lapor supervisor.
