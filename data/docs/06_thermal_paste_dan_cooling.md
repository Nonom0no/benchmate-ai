# SOP-THM-01: Thermal Paste, Pemasangan Cooler, dan Airflow

## Thermal paste
Gunakan thermal paste sebesar biji jagung kecil (sekitar 4 sampai 5 mm) di tengah heatspreader CPU. Untuk CPU dengan heatspreader besar atau banyak chiplet, boleh memakai pola garis tipis. Jangan memakai terlalu banyak karena paste yang meluber dapat mengotori socket. Lepas plastik pelindung di dasar cooler sebelum dipasang.

## Pemasangan cooler
Kencangkan sekrup cooler secara bersilang sedikit demi sedikit agar tekanan merata. Pastikan cooler menempel rata tanpa celah. Sambungkan kabel kipas cooler ke header CPU_FAN, bukan ke header casing. Kabel kipas yang salah header membuat RPM kipas tidak terbaca atau kipas berputar lambat.

## Airflow casing
Konfigurasi minimum setiap build: dua kipas intake di depan dan satu kipas exhaust di belakang. Casing dengan kipas lebih sedikit dari ini berisiko membuat suhu GPU dan CPU naik, terutama saat burn-in. Tekanan udara positif (intake lebih banyak dari exhaust) membantu mengurangi debu. Jangan menghalangi jalur udara dengan kabel yang berantakan.

## Kurva kipas
Atur kurva kipas di BIOS agar kipas CPU mencapai minimal 900 RPM saat beban penuh. Kurva yang terlalu pasif menyebabkan suhu tinggi walaupun cooler dan paste sudah benar.

## Diagnosa suhu tinggi
Bila suhu CPU atau GPU tinggi saat burn-in, periksa berurutan: kipas berputar normal, kabel kipas di header yang benar, jumlah kipas casing sesuai konfigurasi minimum, pemasangan cooler rata, jumlah paste, dan debu pada heatsink. Ulangi burn-in setelah setiap perbaikan.

## Perawatan
Bersihkan debu pada heatsink dan kipas dengan blower tiap kali build diterima untuk servis ulang. Jangan memutar kipas dengan angin kencang tanpa menahan bilahnya agar bearing tidak rusak.
