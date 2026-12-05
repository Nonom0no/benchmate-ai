# SOP-INV-01: Inventaris dan Pengelolaan Stok

## Status stok
Setiap komponen memiliki jumlah stok (`qty_stok`) dan batas minimum (`min_stok`). Status stok ditentukan sebagai berikut:
- **HABIS**: stok 0.
- **MENIPIS**: stok lebih rendah dari batas minimum.
- **AMAN**: stok sama dengan atau di atas batas minimum.

## Pemesanan ulang
Ajukan pemesanan ulang (PO) ke supplier segera setelah stok sebuah komponen berstatus MENIPIS atau HABIS. Lead time supplier Benchmate sekitar 3 sampai 5 hari kerja. Komponen yang dibutuhkan build aktif diprioritaskan dalam PO.

## Substitusi komponen
Bila komponen dalam BOM habis, substitusi boleh dilakukan hanya dengan persetujuan pelanggan. PSU boleh dinaikkan satu tingkat wattage. CPU, GPU, dan motherboard tidak boleh disubstitusi tanpa persetujuan tertulis pelanggan karena memengaruhi performa dan harga.

## Penyimpanan
Simpan komponen di rak sesuai kode lokasi, di dalam antistatic bag, dan jauh dari sinar matahari. Gunakan prinsip FIFO: stok yang masuk lebih dulu dipakai lebih dulu. Jangan menumpuk GPU atau motherboard secara bertindih.

## Komponen DOA
Komponen DOA diberi label merah dan disimpan di rak karantina. Hubungi distributor untuk klaim penggantian dan catat nomor klaim pada catatan build.

## Pemeriksaan berkala
Stok opname dilakukan setiap akhir pekan. Selisih antara stok sistem dan stok fisik dilaporkan ke supervisor.
