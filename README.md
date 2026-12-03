[![make.fun · u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/inifikry/agentquest-badge-makefun/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/inifikry/agentquest-badge-makefun/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

# Show Your AgentQuest Badge

Program Python yang menampilkan satu gambar profil AgentQuest
(1024x1024 PNG) dan menulisnya ke `/output/entry.png`.

Gambar menampilkan: badge AgentQuest (minted 3 Dec 2026, free mint,
BNB Chain), check-in streak 1 hari, alamat wallet lengkap
`HoGn8ZnLJ8en73FfCK5orDEDCEfwkMh7yBApyEdmN1Gk`, dan satu baris
tentang first check-in.

## Layout

- `draw_image.py` — menggambar gambar dengan Pillow dan menulis
  `image.png` di samping script (dijalankan sekali saat build).
- `image.png` — gambar yang sudah digambar, ikut disertakan di repo.
- `main.py` — entrypoint: stdlib saja (tanpa Pillow), hanya
  memvalidasi `image.png` (magic PNG, <= 1 MiB) lalu menyalinnya
  ke `/output/entry.png`.

## Menjalankan

```sh
python3 main.py
```

Entrypoint tidak butuh dependensi apa pun (stdlib saja). Program
deterministik: dijalankan dua kali menghasilkan byte yang identik
(tanpa random, tanpa timestamp, semua digambar dengan kode, tanpa
aset unduhan). Untuk menggambar ulang gambarnya:

```sh
python3 draw_image.py   # butuh Pillow (pip install pillow)
```

## Hasil terverifikasi

- Ukuran: 1024x1024, 94.808 byte (di bawah batas 1 MiB)
- sha256 (2 run, identik):
  `81ab1c8da400789d8903d332c73b1086496a38adc94560c5cbb5ea3c96b604c2`
