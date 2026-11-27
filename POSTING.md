# Cara posting — Doppio poster (make.fun bounty)

Bounty: **Make a Doppio poster, post it on X, win $2** — hadiah $2 untuk
peringkat 1 (skor = likes + reposts + quotes). Deadline: **30 Nov 2026
00:00 WIB**. Submit DIBLOKIR sampai URL post X yang asli ada di `POST.json`.

## Yang harus dilakukan user (dari akun X @Firedrops_IND, publik)

1. Buka file poster: `poster.png` di repo ini (1200×675).
2. Buat post baru di X, lampirkan `poster.png` sebagai gambar post itu
   sendiri (upload ke post, bukan di reply/quote).
3. Teks post — salin persis seperti di bawah (boleh tambah kata-kata sendiri
   SEBELUM caption ini):

   ```
   AI note taker in 60+ languages. No bot joins. Try free: heydoppio.com/?ref=makefun @heydoppio makefun-laurel-planet-flask
   ```

   Play code: `makefun-laurel-planet-flask`. Caption wajib memuat teks di
   atas kata per kata + satu play code.
4. Posting SEBELUM deadline 30 Nov 2026 00:00 WIB. Biarkan post tetap
   publik sampai hasil keluar.
5. Salin link post (tombol Share → Copy link), lalu beri tahu agen:
   `https://x.com/Firedrops_IND/status/<id>`. Agen akan menulisnya ke
   `POST.json`, lalu menjalankan check + submit.

## Tentang poster

- Dibuat di sesi ini dengan Python PIL (`render_poster.py`), logo resmi
  Doppio persis seperti SVG di `RULES.txt` (Outfit 700, lingkaran ungu
  #3B2C56 + coral #F0664A + peach #F4A47E, wordmark "Doppio" dengan "p"
  coral). Latar krem terang, jadi warna #3B2C56 dipakai apa adanya.
- Hook: "Your meeting spoke Bangla + English. Doppio got every word."
- Hanya fakta dari brief: 60+ bahasa, tanpa bot, ringkasan + action items
  langsung setelah meeting, speaker labels, Ask Doppio dengan timestamp,
  audio tidak pernah disimpan (ditranskrip live), gratis 2 jam/bulan tanpa
  kartu. MCP tidak ditampilkan sebagai gratis.
- Revisi: v1 headline ketutup kartu transkrip → v2 font dikecilkan;
  v3 font diganti ke Outfit 700 asli (bukan fallback) + titik "LIVE
  TRANSCRIPT" diperbaiki. File final: `poster.png`, 1200×675, 71.793 byte,
  sha256 `368eb8b6b67b72f9dc14642ad69495948112097d40ebac951e300c27acee045a`.
