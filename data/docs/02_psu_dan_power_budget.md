# SOP-PWR-01: PSU dan Power Budget

## Rumus power budget
Estimasi daya puncak sistem dihitung dengan rumus: daya maksimum CPU + daya maksimum GPU + 70 W untuk platform (motherboard, RAM, SSD, kipas). Nilai daya maksimum CPU dan GPU diambil dari kolom `daya_maks_w`.

Aturan pemilihan PSU: estimasi daya puncak tidak boleh melebihi 85% dari kapasitas PSU. Batas 85% ini menjaga PSU bekerja di rentang efisien dan memberi ruang untuk lonjakan beban sesaat.

## Batas 85% per kapasitas PSU
- PSU 550 W: daya puncak maksimal 467 W
- PSU 650 W: daya puncak maksimal 552 W
- PSU 750 W: daya puncak maksimal 637 W
- PSU 850 W: daya puncak maksimal 722 W

## Pemeriksaan saat burn-in
Saat burn-in, bandingkan daya puncak terukur (`power_max_w`) dengan 85% kapasitas PSU. Kolom `power_persen_psu` pada data burn-in sudah menghitung persentase ini. Bila melebihi 85%, build dinyatakan gagal pada kriteria daya dan PSU wajib dinaikkan satu tingkat wattage atau lebih, lalu burn-in diulang.

## Substitusi PSU
Bila PSU yang direncanakan habis, PSU boleh dinaikkan satu tingkat wattage dengan persetujuan pelanggan. PSU tidak boleh diturunkan ke wattage yang lebih rendah dari rencana.

## Kabel dan konektor
GPU dengan daya maksimum di atas 200 W harus memakai kabel PCIe tersendiri untuk tiap konektor; jangan memakai satu kabel dengan konektor ganda (daisy chain). Untuk konektor 12VHPWR atau 12V-2x6, pastikan terpasang penuh sampai klik dan jangan menekuk kabel tepat di dekat konektor. Kabel CPU 8-pin atau 4+4-pin wajib terpasang di slot CPU, bukan di slot PCIe.

## Sertifikasi 80 PLUS
Sertifikasi 80 PLUS menunjukkan efisiensi, bukan kapasitas. PSU Bronze 650 W dan PSU Gold 650 W memiliki kapasitas yang sama; yang berbeda adalah efisiensi dan umumnya kualitas komponen internalnya.
