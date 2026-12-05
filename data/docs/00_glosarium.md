# Glosarium Istilah Benchmate Build Lab

Dokumen ini menyeragamkan istilah teknis yang dipakai di semua SOP Benchmate Build Lab. Istilah teknis sengaja dipertahankan dalam bahasa Inggris agar sama dengan label di BIOS, datasheet, dan software monitoring.

## Istilah perakitan
- **BOM (Bill of Materials)**: daftar komponen untuk satu build, dari CPU sampai casing.
- **POST (Power-On Self-Test)**: pemeriksaan awal hardware saat komputer dinyalakan. Kondisi **no-POST** berarti sistem menyala tetapi tidak berhasil melewati tahap ini, biasanya layar tetap kosong.
- **XMP / EXPO**: profil kecepatan RAM yang harus di-enable di BIOS. XMP untuk platform Intel, EXPO untuk platform AMD. Tanpa profil ini RAM berjalan di kecepatan dasar.
- **iGPU**: GPU yang terintegrasi di dalam CPU. Tidak semua CPU punya iGPU; CPU seri F dari Intel dan Ryzen 5 5600 tidak punya.
- **Form factor**: ukuran standar motherboard dan casing: ATX, mATX (Micro-ATX), dan ITX.
- **Standoff**: tiang penyangga logam yang menahan motherboard agar tidak menyentuh casing.

## Istilah daya dan suhu
- **PPT / PL2 / TBP**: batas daya maksimum CPU (PPT untuk AMD, PL2 untuk Intel) atau GPU (TBP). Di database Benchmate, kolom `daya_maks_w` memakai nilai ini.
- **Thermal throttling**: penurunan clock otomatis oleh CPU atau GPU karena suhu terlalu tinggi. Tanda bahwa pendinginan tidak memadai.
- **Burn-in**: uji beban penuh selama periode tertentu untuk memastikan build stabil dan suhunya aman sebelum diserahkan ke pelanggan.
- **Power budget**: estimasi total daya puncak sistem yang dibandingkan dengan kapasitas PSU.
- **80 PLUS**: sertifikasi efisiensi PSU (Bronze, Gold, dan seterusnya). Tidak sama dengan kapasitas watt.

## Istilah lingkungan kerja
- **ESD (Electrostatic Discharge)**: pelepasan listrik statis yang dapat merusak komponen elektronik.
- **RH (Relative Humidity)**: kelembapan relatif udara, dalam persen.
- **Ionizer**: alat penetral muatan statis di area bench.
- **Bench**: meja kerja perakitan. Benchmate Build Lab memiliki enam bench: BENCH-1 sampai BENCH-6.

## Istilah operasional
- **DOA (Dead on Arrival)**: komponen baru yang sudah rusak sejak diterima.
- **Run**: satu sesi burn-in untuk satu build. Satu build bisa memiliki lebih dari satu run bila perlu re-run.
- **Re-run**: mengulang burn-in setelah perbaikan.
