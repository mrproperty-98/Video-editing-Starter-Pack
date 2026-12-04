# Video Editing Starter Pack (Claude)

Template repo untuk edit video TikTok talking head guna Claude.
Repo ni ialah "otak" brand korang: peraturan, font, SFX, muzik, brand kit dan style yang menjadi semua disimpan di sini,
jadi setiap video keluar konsisten.

## Mula dalam 5 langkah
1. **Salin template:** buka https://github.com/mrproperty-98/Video-editing-Starter-Pack, tekan **Use this template → Create a new repository**, pilih **Private**, kemudian **Create repository**. (iPhone: kalau butang tak nampak, tekan **aA** dalam Safari → **Request Desktop Website**.)
2. **Sambung ke Claude:** sambungkan akaun GitHub korang ke Claude, kemudian buka sesi kerja pada repo baru tu.
3. **Pasang skills:** tampal prompt dalam `SKILLS.md`, semak PR, merge.
4. **Isi brand kit:** buka `styles/brands/akaun-saya/brand.md`, isi warna, font, logo dan CTA.
   Masukkan SFX ke `sfx/<kategori>/` dan muzik ke `music/` (yang korang ada lesen sahaja).
5. **Video pertama:** guna prompt #1 dalam `PROMPTS.md`.

## Isi repo
| Folder / fail | Apa dia |
|---|---|
| `CLAUDE.md` | Peraturan yang Claude baca setiap sesi — ubah ikut cara kerja korang |
| `SKILLS.md` | Senarai skill edit video + cara pasang |
| `PROMPTS.md` | Cheat sheet prompt |
| `AVATAR.md` | Cara buat avatar 3D guna ChatGPT |
| `styles/brands/` | Brand kit setiap akaun |
| `styles/recipes/` | Resipi style: **style avatar**, **style break phone**, dan style yang korang simpan |
| `sfx/` | Sound effect ikut kategori + `manifest.csv` |
| `music/` | Muzik latar (berlesen / dijana / CC0) |
| `fonts/` | Anton, Bebas Neue, Poppins (OFL — boleh guna komersial) |
| `scripts/add-music.sh` | Letak muzik latar, auto duck bawah suara, −14 LUFS |
| `scripts/add-sfx.sh` | Letak SFX ikut saat: `nama@saat[:volume]` |
| `scripts/avatar/` | Potong pose avatar, prep suara |
| `scripts/matte/` | Matte ISNet untuk style break phone |
| `scripts/breakphone/cut.py` | Potong dead air + bina lapisan frame break |
| `guidelines/` | Checklist TikTok Community Guidelines |
| `projects/` | Projek video: `projects/<akaun>/<nama-video>/` |

## Peraturan emas
- **Preview dulu** → komen → baru tulis **"final render"**.
- Muzik dan SFX mesti selamat hak cipta. Trending sound tambah dalam app TikTok.
- Setiap video lulus checklist Community Guidelines.
- Style yang menjadi → bagi nama → simpan → guna semula.
