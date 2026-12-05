# SOP-KOMP-01: Pemeriksaan Kompatibilitas Komponen

Semua BOM wajib diperiksa kompatibilitasnya sebelum status build berpindah dari `antri_rakit` ke `dirakit`. BOM yang tidak kompatibel tidak boleh dirakit.

## Socket CPU dan motherboard
Socket CPU harus sama persis dengan socket motherboard. AM4 hanya untuk CPU AM4, AM5 hanya untuk CPU AM5, dan LGA1700 untuk CPU Intel generasi ke-12 sampai ke-14. Cooler juga harus mendukung socket tersebut dan membawa bracket yang sesuai.

## Tipe RAM
Tipe RAM ditentukan oleh motherboard, bukan oleh CPU. Motherboard AM5 hanya mendukung DDR5. Motherboard AM4 hanya mendukung DDR4. Untuk LGA1700 tersedia board DDR4 dan board DDR5, dan tipe di board harus sama dengan tipe modul. DDR4 dan DDR5 tidak bisa dipasang bergantian karena posisi notch berbeda; memaksa pemasangan dapat merusak slot. Selalu pasang 2 modul agar berjalan dalam dual-channel.

## Form factor motherboard dan casing
Casing ATX menerima motherboard ATX, mATX, dan ITX. Casing mATX hanya menerima mATX dan ITX. Motherboard ATX tidak boleh dipasang di casing mATX.

## Panjang GPU
Panjang GPU (`panjang_mm`) harus lebih kecil dari batas casing (`maks_gpu_mm`) dikurangi margin 20 mm untuk kabel dan airflow. Contoh: casing dengan batas 300 mm hanya boleh dipakai untuk GPU sampai 280 mm. GPU yang lebih panjang dari batas casing sama sekali tidak boleh dipasang.

## Kapasitas cooler
Kapasitas pendingin (`kapasitas_pendingin_w`) harus lebih besar atau sama dengan daya maksimum CPU (`daya_maks_w`). CPU dengan daya maksimum di atas 150 W wajib memakai cooler 220 W ke atas atau AIO. Bila kapasitas cooler hanya sedikit di atas daya CPU (selisih kurang dari 10%), pasangan itu dianggap marginal: boleh dirakit, tetapi suhu CPU harus dipantau ketat saat burn-in.

## BIOS
Motherboard generasi lama mungkin perlu BIOS update agar mengenali CPU baru. Lakukan BIOS update lebih dulu bila versi BIOS motherboard lebih lama dari yang dibutuhkan CPU, mengacu pada CPU support list vendor motherboard.

## Pencatatan hasil
Catat hasil pemeriksaan pada catatan build: `kompatibel` atau `tidak kompatibel` beserta alasannya. Untuk BOM yang tidak kompatibel, ajukan penggantian komponen ke pelanggan sebelum merakit.
