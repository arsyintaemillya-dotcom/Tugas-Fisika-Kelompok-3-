# Simulasi Gerak Melingkar Beraturan

Tugas Fisika Dasar I - TI-B. Simulasi dibuat dengan Python (matplotlib).

## Fitur
- Input angka: jari-jari (r), massa (m), frekuensi (f)
- Output perhitungan: periode, kecepatan sudut, kecepatan linear, percepatan sentripetal, gaya sentripetal
- Animasi: bola bergerak melingkar, vektor kecepatan (tangensial) dan gaya/percepatan sentripetal (menuju pusat), sudut, grafik x(t) dan y(t), data real-time

## Rumus
- T = 1/f
- w = 2 pi f
- v = w r
- a_s = w^2 r = v^2 / r
- F_s = m a_s

## Cara menjalankan
```
pip install -r requirements.txt
python gerak_melingkar.py
```
Atau langsung dengan angka:
```
python gerak_melingkar.py --r 2 --m 0.5 --f 0.5
```
Simpan sebagai GIF:
```
python gerak_melingkar.py --r 2 --m 0.5 --f 0.5 --simpan
```
