# quizcli

Aplikasi kuis terminal berbasis Python standar dengan soal dari file **JSON**, pengacakan urutan otomatis, dan penyimpanan riwayat skor.

## Fitur
- Membaca daftar soal dari JSON.
- Mengacak urutan soal (`--seed` opsional untuk reproduksi).
- Menyimpan riwayat skor ke `skor.json`.

## Cara Instal
Pastikan Python 3.9+ sudah terpasang.

```bash
cd 19-quizcli
```

## Contoh Pakai
```bash
python quizcli.py soal.json --player "Budi" --scores skor.json
```

Menjalankan unit test:
```bash
python -m unittest -v
```
