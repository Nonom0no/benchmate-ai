# SOP-ESD-01: Pengendalian ESD di Bench

ESD dapat merusak komponen tanpa tanda yang terlihat, sehingga kerusakan baru muncul beberapa minggu setelah build diserahkan. Semua teknisi wajib mengikuti SOP ini di setiap bench.

## Kondisi lingkungan bench
- Kelembapan target: 40 sampai 60% RH.
- Suhu ruang target: 22 sampai 28 derajat Celsius.
- Ionizer di bench harus aktif selama jam kerja.

## Tindakan saat kelembapan rendah
Kelembapan di bawah 40% RH meningkatkan risiko ESD. Pada kondisi ini ionizer wajib aktif dan wrist strap wajib dipakai tanpa pengecualian. Bila kelembapan turun di bawah 35% RH dan ionizer mati, hentikan penanganan komponen sensitif (CPU, RAM, SSD, GPU) di bench tersebut sampai kondisi pulih. Bila kelembapan di bawah 40% RH berlangsung lebih dari 2 jam, laporkan ke supervisor dan nyalakan humidifier.

## Tindakan saat kelembapan tinggi
Kelembapan di atas 60% RH berisiko menimbulkan kondensasi dan korosi pada konektor. Kurangi kelembapan dengan dehumidifier dan jangan menyimpan komponen terbuka di bench.

## Alat pelindung
- Wrist strap dipakai oleh setiap teknisi dan diuji di awal shift.
- ESD mat di bench harus terhubung ke grounding yang sama dengan wrist strap.
- Komponen disimpan di antistatic bag sampai saat dipasang.

## Aturan penanganan
- Pegang komponen pada tepi PCB; jangan menyentuh pin, kontak emas, atau chip.
- Jangan meletakkan komponen di atas kardus, karpet, atau plastik biasa.
- Hindari pakaian berbahan sintetis saat menangani CPU dan RAM.
- Pasang CPU, RAM, dan SSD dengan wrist strap terpasang dan motherboard berada di atas ESD mat atau kotak motherboard.

## Pelaporan
Setiap pembacaan RH di bawah 40% atau ionizer mati dicatat oleh sistem monitoring bench. Teknisi yang melihat kondisi ini wajib memberi tahu supervisor shift.
