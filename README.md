# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/khaliefk/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/khaliefk/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry buat bounty [Famous Last Words Before Prod Breaks](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) di make.fun.

## Isi entry

Satu baris ini:

> I verified last night's backup: 0 bytes, so restores are instant and bring back nothing. Dropping the users table now.

Backup semalam katanya sudah dicek. Ukurannya nol byte. Restore jadi cepat karena memang tidak ada yang dikembalikan. Habis itu tabel users di-drop.

## Cara jalan

```sh
python3 main.py
```

Program menulis baris di atas ke `/output/entry.txt`. Kalau folder `/output` gagal dibuat, file ditulis ke `./entry.txt` di folder kerja sekarang. Python 3 saja, tanpa library tambahan, tanpa jaringan, tanpa file input.

## Lisensi

MIT. Lihat [LICENSE](LICENSE).
