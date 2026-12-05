"""Generator data sintesis Benchmate Build Lab (SEMUA DATA FIKTIF).

Deterministik (seed tetap), jadi hasil demo selalu konsisten.
Jalankan dari root proyek:  python scripts/generate_data.py
"""
import math
import random
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "benchmate.db"
NOW = datetime(2026, 12, 4, 10, 0)  # "waktu sekarang" fiktif untuk seluruh data
rng = random.Random(42)

SCHEMA = """
DROP TABLE IF EXISTS meta;
DROP TABLE IF EXISTS komponen;
DROP TABLE IF EXISTS build;
DROP TABLE IF EXISTS burnin_run;
DROP TABLE IF EXISTS burnin_telemetri;
DROP TABLE IF EXISTS kondisi_bench;

CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);

CREATE TABLE komponen (
  sku TEXT PRIMARY KEY, kategori TEXT, merek TEXT, model TEXT, spesifikasi TEXT,
  socket TEXT, tipe_ram TEXT, form_factor TEXT,
  daya_maks_w INTEGER, watt_psu INTEGER, kapasitas_pendingin_w INTEGER,
  panjang_mm INTEGER, maks_gpu_mm INTEGER,
  qty_stok INTEGER, min_stok INTEGER, harga_idr INTEGER, lokasi_rak TEXT
);

CREATE TABLE build (
  build_id TEXT PRIMARY KEY, pelanggan TEXT, paket TEXT, status TEXT, bench_id TEXT,
  teknisi TEXT, tanggal_masuk TEXT, tenggat TEXT,
  sku_cpu TEXT, sku_gpu TEXT, sku_motherboard TEXT, sku_ram TEXT,
  sku_ssd TEXT, sku_psu TEXT, sku_cooler TEXT, sku_casing TEXT, catatan TEXT
);

CREATE TABLE burnin_run (
  run_id INTEGER PRIMARY KEY AUTOINCREMENT, build_id TEXT, mulai TEXT,
  durasi_target_menit INTEGER, durasi_berjalan_menit INTEGER, status_run TEXT,
  cpu_temp_max_c REAL, cpu_temp_avg_c REAL, gpu_temp_max_c REAL, gpu_temp_avg_c REAL,
  power_max_w REAL, psu_watt INTEGER, power_persen_psu REAL,
  fan_cpu_rpm_min_load INTEGER, throttling_terdeteksi INTEGER, ram_errors INTEGER,
  hasil_tercatat TEXT, catatan_teknisi TEXT
);

CREATE TABLE burnin_telemetri (
  run_id INTEGER, build_id TEXT, menit INTEGER, cpu_temp_c REAL, gpu_temp_c REAL,
  power_w REAL, fan_cpu_rpm INTEGER, throttling INTEGER
);

CREATE TABLE kondisi_bench (
  waktu TEXT, bench_id TEXT, suhu_c REAL, kelembapan_rh REAL, ionizer_aktif INTEGER
);
CREATE INDEX idx_tele_build ON burnin_telemetri(build_id);
CREATE INDEX idx_bench ON kondisi_bench(bench_id, waktu);
"""

# ---------------------------------------------------------------- komponen
KOMPONEN = []


def c(sku, kat, merek, model, spek, qty, min_stok, harga, rak, **kw):
    KOMPONEN.append(dict(sku=sku, kategori=kat, merek=merek, model=model, spesifikasi=spek,
                         qty_stok=qty, min_stok=min_stok, harga_idr=harga, lokasi_rak=rak, **kw))


# CPU (daya_maks_w = PPT/PL2 maksimum)
c("CPU-R5-5600", "CPU", "AMD", "Ryzen 5 5600", "6C/12T, socket AM4, tanpa iGPU, daya maks 76W", 6, 3, 1_900_000, "A1", socket="AM4", tipe_ram="DDR4", daya_maks_w=76)
c("CPU-R5-7600", "CPU", "AMD", "Ryzen 5 7600", "6C/12T, socket AM5, iGPU, PPT 88W", 5, 3, 3_100_000, "A1", socket="AM5", tipe_ram="DDR5", daya_maks_w=88)
c("CPU-R7-7700", "CPU", "AMD", "Ryzen 7 7700", "8C/16T, socket AM5, iGPU, PPT 88W", 3, 2, 4_300_000, "A1", socket="AM5", tipe_ram="DDR5", daya_maks_w=88)
c("CPU-I5-12400F", "CPU", "Intel", "Core i5-12400F", "6C/12T, LGA1700, tanpa iGPU, PL2 117W", 4, 3, 2_100_000, "A2", socket="LGA1700", tipe_ram="DDR4/DDR5", daya_maks_w=117)
c("CPU-I5-13400F", "CPU", "Intel", "Core i5-13400F", "10C/16T, LGA1700, tanpa iGPU, PL2 148W", 4, 3, 2_900_000, "A2", socket="LGA1700", tipe_ram="DDR4/DDR5", daya_maks_w=148)
c("CPU-I7-13700K", "CPU", "Intel", "Core i7-13700K", "16C/24T, LGA1700, iGPU, PL2 253W", 2, 2, 6_500_000, "A2", socket="LGA1700", tipe_ram="DDR4/DDR5", daya_maks_w=253)

# GPU
c("GPU-RX7600", "GPU", "AMD", "Radeon RX 7600 8GB", "8GB GDDR6, TBP 165W, 2 fan", 4, 2, 3_900_000, "B1", daya_maks_w=165, panjang_mm=240)
c("GPU-4060", "GPU", "NVIDIA", "GeForce RTX 4060 8GB Dual", "8GB GDDR6, TBP 115W, 2 fan", 3, 2, 4_700_000, "B1", daya_maks_w=115, panjang_mm=242)
c("GPU-4060TI", "GPU", "NVIDIA", "GeForce RTX 4060 Ti 8GB Dual", "8GB GDDR6, TBP 160W, 2 fan", 3, 2, 6_800_000, "B1", daya_maks_w=160, panjang_mm=244)
c("GPU-4070", "GPU", "NVIDIA", "GeForce RTX 4070 12GB Dual", "12GB GDDR6X, TBP 200W, 2 fan", 1, 2, 9_300_000, "B2", daya_maks_w=200, panjang_mm=267)
c("GPU-4070S-DUAL", "GPU", "NVIDIA", "GeForce RTX 4070 Super 12GB Dual", "12GB GDDR6X, TBP 220W, 2 fan", 2, 2, 10_800_000, "B2", daya_maks_w=220, panjang_mm=267)
c("GPU-4070S-TRI", "GPU", "NVIDIA", "GeForce RTX 4070 Super 12GB Triple Fan OC", "12GB GDDR6X, TBP 220W, 3 fan, versi panjang", 1, 1, 11_500_000, "B2", daya_maks_w=220, panjang_mm=336)
c("GPU-RX7800XT", "GPU", "AMD", "Radeon RX 7800 XT 16GB", "16GB GDDR6, TBP 263W, 3 fan", 2, 1, 8_800_000, "B3", daya_maks_w=263, panjang_mm=320)

# Motherboard
c("MB-B550M-D4", "Motherboard", "MSI", "B550M DDR4", "AM4, DDR4, mATX", 5, 3, 1_700_000, "C1", socket="AM4", tipe_ram="DDR4", form_factor="mATX")
c("MB-B650M-D5", "Motherboard", "Gigabyte", "B650M DDR5", "AM5, DDR5, mATX", 4, 3, 2_300_000, "C1", socket="AM5", tipe_ram="DDR5", form_factor="mATX")
c("MB-B650-ATX-D5", "Motherboard", "ASUS", "B650 ATX DDR5", "AM5, DDR5, ATX", 3, 2, 3_000_000, "C1", socket="AM5", tipe_ram="DDR5", form_factor="ATX")
c("MB-B760M-D4", "Motherboard", "MSI", "B760M DDR4", "LGA1700, DDR4, mATX", 4, 3, 2_000_000, "C2", socket="LGA1700", tipe_ram="DDR4", form_factor="mATX")
c("MB-B760-ATX-D5", "Motherboard", "ASUS", "B760 ATX DDR5", "LGA1700, DDR5, ATX", 3, 2, 2_800_000, "C2", socket="LGA1700", tipe_ram="DDR5", form_factor="ATX")
c("MB-Z790-ATX-D5", "Motherboard", "Gigabyte", "Z790 ATX DDR5", "LGA1700, DDR5, ATX, VRM kuat", 2, 2, 4_600_000, "C2", socket="LGA1700", tipe_ram="DDR5", form_factor="ATX")

# RAM
c("RAM-D4-16-3200", "RAM", "Kingston", "DDR4 16GB (2x8GB) 3200MHz", "DDR4 2x8GB 3200MHz", 8, 4, 520_000, "D1", tipe_ram="DDR4")
c("RAM-D4-32-3200", "RAM", "Kingston", "DDR4 32GB (2x16GB) 3200MHz", "DDR4 2x16GB 3200MHz", 4, 2, 1_000_000, "D1", tipe_ram="DDR4")
c("RAM-D5-16-5600", "RAM", "Corsair", "DDR5 16GB (2x8GB) 5600MHz", "DDR5 2x8GB 5600MHz", 6, 4, 750_000, "D2", tipe_ram="DDR5")
c("RAM-D5-32-6000", "RAM", "Corsair", "DDR5 32GB (2x16GB) 6000MHz", "DDR5 2x16GB 6000MHz", 2, 3, 1_550_000, "D2", tipe_ram="DDR5")

# SSD
c("SSD-NV-500", "SSD", "WD", "NVMe M.2 500GB", "NVMe Gen4 500GB", 10, 4, 650_000, "E1")
c("SSD-NV-1T", "SSD", "WD", "NVMe M.2 1TB", "NVMe Gen4 1TB", 7, 4, 1_050_000, "E1")
c("SSD-NV-2T", "SSD", "WD", "NVMe M.2 2TB", "NVMe Gen4 2TB", 2, 2, 1_900_000, "E1")

# PSU
c("PSU-550-B", "PSU", "Seasonic", "550W 80+ Bronze", "550W 80 PLUS Bronze", 5, 3, 750_000, "F1", watt_psu=550)
c("PSU-650-B", "PSU", "Seasonic", "650W 80+ Bronze", "650W 80 PLUS Bronze", 4, 3, 950_000, "F1", watt_psu=650)
c("PSU-750-G", "PSU", "Corsair", "750W 80+ Gold", "750W 80 PLUS Gold", 0, 3, 1_450_000, "F2", watt_psu=750)
c("PSU-850-G", "PSU", "Corsair", "850W 80+ Gold", "850W 80 PLUS Gold", 2, 2, 1_850_000, "F2", watt_psu=850)

# Cooler
c("COOL-AIR-150", "Cooler", "DeepCool", "Air Tower 150W", "Air cooler tower, kapasitas 150W, AM4/AM5/LGA1700", 7, 3, 350_000, "G1", kapasitas_pendingin_w=150, socket="AM4/AM5/LGA1700")
c("COOL-AIR-220", "Cooler", "Thermalright", "Air Dual Tower 220W", "Air cooler dual tower, kapasitas 220W, AM4/AM5/LGA1700", 3, 2, 600_000, "G1", kapasitas_pendingin_w=220, socket="AM4/AM5/LGA1700")
c("COOL-AIO-240", "Cooler", "Arctic", "AIO 240mm", "Liquid cooler AIO 240mm bawaan pabrik, kapasitas 280W, AM4/AM5/LGA1700", 2, 2, 1_400_000, "G2", kapasitas_pendingin_w=280, socket="AM4/AM5/LGA1700")

# Casing
c("CASE-MATX-300", "Casing", "Cooler Master", "mATX Mid Tower", "Casing mATX, batas panjang GPU 300mm", 5, 2, 650_000, "H1", form_factor="mATX", maks_gpu_mm=300)
c("CASE-ATX-330", "Casing", "NZXT", "ATX Mid Tower", "Casing ATX, batas panjang GPU 330mm", 4, 2, 900_000, "H1", form_factor="ATX", maks_gpu_mm=330)
c("CASE-ATX-360", "Casing", "Lian Li", "ATX Mid Tower Airflow", "Casing ATX, batas panjang GPU 360mm", 3, 2, 1_300_000, "H2", form_factor="ATX", maks_gpu_mm=360)

# Aksesoris
c("ACC-PASTE", "Aksesoris", "Arctic", "Thermal paste 4g", "Thermal paste MX-4 4 gram", 12, 5, 60_000, "I1")
c("ACC-FAN-120", "Aksesoris", "Arctic", "Casing fan 120mm", "Kipas casing 120mm PWM", 3, 6, 85_000, "I1")
c("ACC-WRIST", "Aksesoris", "Generic", "ESD wrist strap", "Gelang antistatik dengan kabel grounding", 2, 4, 45_000, "I2")

# ---------------------------------------------------------------- build
TEMPLATES = {
    "T1": ("Gaming 1080p AM4", dict(cpu="CPU-R5-5600", gpu="GPU-RX7600", mb="MB-B550M-D4", ram="RAM-D4-16-3200", ssd="SSD-NV-500", psu="PSU-550-B", cooler="COOL-AIR-150", case="CASE-MATX-300")),
    "T2": ("Entry Intel", dict(cpu="CPU-I5-12400F", gpu="GPU-4060", mb="MB-B760M-D4", ram="RAM-D4-16-3200", ssd="SSD-NV-500", psu="PSU-550-B", cooler="COOL-AIR-150", case="CASE-MATX-300")),
    "T3": ("Gaming 1440p AM5", dict(cpu="CPU-R5-7600", gpu="GPU-4060TI", mb="MB-B650M-D5", ram="RAM-D5-16-5600", ssd="SSD-NV-1T", psu="PSU-650-B", cooler="COOL-AIR-150", case="CASE-ATX-330")),
    "T4": ("Gaming 1440p Intel", dict(cpu="CPU-I5-13400F", gpu="GPU-4070", mb="MB-B760-ATX-D5", ram="RAM-D5-16-5600", ssd="SSD-NV-1T", psu="PSU-750-G", cooler="COOL-AIR-220", case="CASE-ATX-330")),
    "T5": ("Creator Intel", dict(cpu="CPU-I7-13700K", gpu="GPU-4070S-DUAL", mb="MB-Z790-ATX-D5", ram="RAM-D5-32-6000", ssd="SSD-NV-2T", psu="PSU-850-G", cooler="COOL-AIO-240", case="CASE-ATX-360")),
    "T6": ("Creator AM5", dict(cpu="CPU-R7-7700", gpu="GPU-4070S-DUAL", mb="MB-B650-ATX-D5", ram="RAM-D5-32-6000", ssd="SSD-NV-1T", psu="PSU-750-G", cooler="COOL-AIR-220", case="CASE-ATX-360")),
}

PELANGGAN = ["Budi Santoso", "Rina Wijaya", "CV Kreasi Digital", "Dewi Lestari", "Agus Pratama", "Studio Pixel Nusantara",
             "Nadia Putri", "Fajar Ramadhan", "Maya Anggraini", "Hendra Gunawan", "Siti Rahmawati", "Rizky Maulana",
             "Toko Komputer Maju", "Lina Marlina", "Yoga Prakoso", "Citra Dewanti", "Bagas Setiawan", "Eko Wahyudi",
             "Putri Ayu", "Kantor Notaris Hartono", "Dimas Aditya", "Ratna Sari", "Wahyu Hidayat", "Intan Permata",
             "Fikri Alamsyah", "Galih Nugroho"]
TEKNISI = ["Andi", "Sari", "Dimas"]

# (id, template, status, bench, ovr_komponen, run_ovr, catatan_build, masuk_override, mulai_run_override)
SPEC = [
    (1, "T1", "dikirim", "BENCH-1", {}, {}, None),
    (2, "T2", "dikirim", "BENCH-2", {}, {}, None),
    (3, "T3", "dikirim", "BENCH-3", {}, {}, None),
    (4, "T4", "dikirim", "BENCH-4", {}, {}, None),
    (5, "T1", "dikirim", "BENCH-5", {}, {}, None),
    (6, "T5", "dikirim", "BENCH-6", {}, {}, None),
    (7, "T3", "dikirim", "BENCH-1", {}, {}, None),
    (8, "T2", "dikirim", "BENCH-2", {}, {}, None),
    (9, "T6", "dikirim", "BENCH-3", {}, {}, None),
    (10, "T4", "dikirim", "BENCH-4", {}, {}, None),
    (11, "T3", "dikirim", "BENCH-5", {}, {}, None),
    (12, "T1", "siap_kirim", "BENCH-6", {}, {}, None),
    (13, "T5", "siap_kirim", "BENCH-1", {}, {}, None),
    (14, "T2", "qc", "BENCH-2", {}, {}, None),
    (15, "T3", "qc", "BENCH-3", {}, {}, None),
    (16, "T6", "siap_kirim", "BENCH-5", {}, {}, None),
    # --- kasus khusus untuk demo ---
    (17, "T4", "gagal_burnin", "BENCH-3", {}, dict(gpu_plateau=88.0, gpu_ramp=(60, 92.0), throttle_from=75,
        hasil="gagal", catatan="Hanya 1 exhaust fan casing terpasang saat burn-in. GPU naik di atas 90 C setelah menit ke-60 dan mulai throttling."),
     "Menunggu analisis airflow casing."),
    (18, "T4", "burn_in", "BENCH-5", dict(cooler="COOL-AIR-150"), dict(cpu_plateau=90.0, fan_load=760, hasil="berjalan", mulai=NOW - timedelta(minutes=55)),
     "Cooler diganti ke COOL-AIR-150 sesuai permintaan pelanggan (budget)."),
    (19, "T4", "gagal_burnin", "BENCH-2", dict(cpu="CPU-I7-13700K", cooler="COOL-AIO-240", psu="PSU-550-B"), dict(hasil="gagal",
        catatan="Puncak daya melewati batas PSU. Menunggu penggantian PSU lalu re-run."),
     "Pelanggan upgrade CPU ke i7-13700K, PSU belum diganti."),
    (20, "T3", "burn_in", "BENCH-1", {}, dict(hasil="berjalan", mulai=NOW - timedelta(minutes=30)), None),
    (21, "T3", "gagal_burnin", "BENCH-6", {}, dict(ram_errors=3, hasil="gagal",
        catatan="memtest: 3 error pada pass pertama. Modul RAM belum diganti."), "Menunggu keputusan pelanggan soal penggantian RAM."),
    (22, "T5", "burn_in", "BENCH-4", {}, dict(gpu_plateau=85.5, hasil="berjalan", mulai=NOW - timedelta(minutes=85)), None),
    (23, "T6", "dirakit", "BENCH-3", {}, None, None),
    (24, "T1", "antri_rakit", None, {}, None, None),
    (25, "T3", "antri_rakit", None, dict(ram="RAM-D4-16-3200"), None, "BOM belum diverifikasi kompatibilitasnya."),
    (26, "T6", "antri_rakit", None, dict(gpu="GPU-4070S-TRI", mb="MB-B650M-D5", case="CASE-MATX-300"), None, "BOM belum diverifikasi kompatibilitasnya."),
]
MASUK_OVERRIDE = {18: datetime(2026, 12, 2, 14, 0), 20: datetime(2026, 12, 3, 10, 0), 22: datetime(2026, 12, 3, 15, 0),
                  23: datetime(2026, 12, 3, 16, 30), 24: datetime(2026, 12, 4, 8, 15), 25: datetime(2026, 12, 4, 8, 40),
                  26: datetime(2026, 12, 4, 9, 10)}

CPU_PLATEAU = {"CPU-R5-5600": 68, "CPU-I5-12400F": 70, "CPU-R5-7600": 74, "CPU-I5-13400F": 76, "CPU-R7-7700": 77, "CPU-I7-13700K": 80}
GPU_PLATEAU = {"GPU-4060": 66, "GPU-4060TI": 68, "GPU-4070": 71, "GPU-4070S-DUAL": 74, "GPU-4070S-TRI": 72, "GPU-RX7600": 70, "GPU-RX7800XT": 75}


def series(bom, minutes, o):
    """Telemetri tiap 5 menit dari menit 0 sampai `minutes`."""
    kom = {k["sku"]: k for k in KOMPONEN}
    cpu_p = o.get("cpu_plateau", CPU_PLATEAU[bom["cpu"]])
    gpu_p = o.get("gpu_plateau", GPU_PLATEAU[bom["gpu"]])
    pw_p = o.get("power_plateau", kom[bom["cpu"]]["daya_maks_w"] * 0.85 + kom[bom["gpu"]]["daya_maks_w"] * 0.95 + 70)
    fan_load = o.get("fan_load", rng.randint(1350, 1650))
    ramp, thr_from = o.get("gpu_ramp"), o.get("throttle_from")
    rows = []
    for m in range(0, minutes + 1, 5):
        k = 1 - math.exp(-m / 12)
        gp = gpu_p
        if ramp and m >= ramp[0]:
            gp = gpu_p + (ramp[1] - gpu_p) * min(1, (m - ramp[0]) / 20)
        rows.append(dict(
            menit=m,
            cpu=round(38 + (cpu_p - 38) * k + rng.gauss(0, 0.8), 1),
            gpu=round(36 + (gp - 36) * k + rng.gauss(0, 0.7), 1),
            pw=round(60 + (pw_p - 60) * k + rng.gauss(0, 6), 1),
            fan=int(800 + (fan_load - 800) * k + rng.gauss(0, 25)),
            thr=1 if thr_from is not None and m >= thr_from else 0))
    return rows


def main():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.executescript(SCHEMA)
    kom = {k["sku"]: k for k in KOMPONEN}

    cols = ["sku", "kategori", "merek", "model", "spesifikasi", "socket", "tipe_ram", "form_factor", "daya_maks_w", "watt_psu",
            "kapasitas_pendingin_w", "panjang_mm", "maks_gpu_mm", "qty_stok", "min_stok", "harga_idr", "lokasi_rak"]
    con.executemany(f"INSERT INTO komponen ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})",
                    [[k.get(col) for col in cols] for k in KOMPONEN])

    for (n, tpl, status, bench, ovr, run_ovr, cat_build) in SPEC:
        paket, bom = TEMPLATES[tpl]
        bom = {**bom, **ovr}
        bid = f"B-{n:03d}"
        masuk = MASUK_OVERRIDE.get(n) or (datetime(2026, 11, 10, 9, 0) + timedelta(days=n, hours=rng.randint(0, 6)))
        con.execute("INSERT INTO build VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            bid, PELANGGAN[(n - 1) % len(PELANGGAN)], paket, status, bench, TEKNISI[n % 3],
            masuk.strftime("%Y-%m-%d %H:%M"), (masuk + timedelta(days=5)).strftime("%Y-%m-%d"),
            bom["cpu"], bom["gpu"], bom["mb"], bom["ram"], bom["ssd"], bom["psu"], bom["cooler"], bom["case"], cat_build))

        if status in ("antri_rakit", "dirakit"):
            continue
        # --- burn-in run ---
        o = run_ovr or {}
        running = o.get("hasil") == "berjalan"
        mulai = o.get("mulai") or (masuk + timedelta(days=1, hours=rng.randint(0, 3)))
        total = 120
        elapsed = int((NOW - mulai).total_seconds() // 60) // 5 * 5 if running else total
        data = series(bom, min(elapsed, total), o)
        psu_w = kom[bom["psu"]]["watt_psu"]
        loaded = [r for r in data if r["menit"] >= 15] or data
        pmax = max(r["pw"] for r in data)
        hasil = o.get("hasil", "lulus")
        cur = con.execute("INSERT INTO burnin_run (build_id,mulai,durasi_target_menit,durasi_berjalan_menit,status_run,"
                          "cpu_temp_max_c,cpu_temp_avg_c,gpu_temp_max_c,gpu_temp_avg_c,power_max_w,psu_watt,power_persen_psu,"
                          "fan_cpu_rpm_min_load,throttling_terdeteksi,ram_errors,hasil_tercatat,catatan_teknisi) "
                          "VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            bid, mulai.strftime("%Y-%m-%d %H:%M"), total, data[-1]["menit"], "berjalan" if running else "selesai",
            max(r["cpu"] for r in data), round(sum(r["cpu"] for r in loaded) / len(loaded), 1),
            max(r["gpu"] for r in data), round(sum(r["gpu"] for r in loaded) / len(loaded), 1),
            pmax, psu_w, round(pmax / psu_w * 100, 1), min(r["fan"] for r in loaded),
            1 if any(r["thr"] for r in data) else 0, o.get("ram_errors", 0), hasil, o.get("catatan")))
        run_id = cur.lastrowid
        con.executemany("INSERT INTO burnin_telemetri VALUES (?,?,?,?,?,?,?,?)",
                        [(run_id, bid, r["menit"], r["cpu"], r["gpu"], r["pw"], r["fan"], r["thr"]) for r in data])

    # --- kondisi bench: tiap jam selama 48 jam terakhir ---
    for b in range(1, 7):
        bench = f"BENCH-{b}"
        for h in range(47, -1, -1):
            t = NOW - timedelta(hours=h)
            phase = 2 * math.pi * (t.hour - 14) / 24
            suhu = 25.3 + b * 0.15 + 1.2 * math.cos(phase) + rng.gauss(0, 0.25)
            rh = 53 - b * 0.4 + 3.0 * math.cos(phase + math.pi) + rng.gauss(0, 0.6)
            ion = 1
            if bench == "BENCH-4" and h <= 7:  # kelembapan anjlok + ionizer mati
                rh = 39.0 - (7 - h) * 0.9 + rng.gauss(0, 0.4)
                ion = 0
            if bench == "BENCH-2" and h <= 3:  # suhu ruang naik
                suhu = 30.2 + (3 - h) * 0.4 + rng.gauss(0, 0.15)
            con.execute("INSERT INTO kondisi_bench VALUES (?,?,?,?,?)",
                        (t.strftime("%Y-%m-%d %H:%M"), bench, round(suhu, 1), round(rh, 1), ion))

    con.executemany("INSERT INTO meta VALUES (?,?)", [
        ("referensi_waktu", NOW.strftime("%Y-%m-%d %H:%M")), ("zona_waktu", "WIB"),
        ("nama_workshop", "Benchmate Build Lab"), ("catatan", "SELURUH DATA FIKTIF untuk keperluan tugas.")])
    con.commit()

    print("DB dibuat:", DB_PATH)
    for t in ("komponen", "build", "burnin_run", "burnin_telemetri", "kondisi_bench"):
        print(f"  {t}: {con.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]} baris")
    con.close()


if __name__ == "__main__":
    main()
