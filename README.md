# robot-elyaswisnu

Proyek praktikum Version Control dan CI untuk robotika.
Berisi pengendali PID sederhana (dengan anti-windup) dan simulasi motor.

## Struktur repositori
- `firmware/` : program PID, simulasi, dan unit test
- `ros2_ws/src/` : kerangka paket ROS 2 (belum berisi kode)
- `hardware/`, `docker/`, `docs/` : kerangka untuk pengembangan berikutnya
- `.github/workflows/` : pipeline CI

## Instalasi
```bash
git clone https://github.com/ElyasWP-Codes/robot-elyaswisnu.git
cd robot-elyaswisnu
python -m pip install pytest
```

## Cara menjalankan
```bash
python firmware/main.py
```

## Cara menguji
```bash
python -m pytest firmware -v
```
Jika ROS 2 aktif dan pytest error, gunakan `PYTHONPATH= python -m pytest firmware -v`.
