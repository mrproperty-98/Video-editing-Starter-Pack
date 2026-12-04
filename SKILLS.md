# Skills untuk edit video (talking head)

Skill = fail arahan yang Claude baca supaya dia pandai buat satu kerja. Dalam repo ni, skill disimpan dalam `.claude/skills/<nama>/`.

## Cara pasang (paling senang)
Buka sesi Claude yang disambung ke repo ni, kemudian tampal prompt ni:

> Pasang skills dalam SKILLS.md ke `.claude/skills/` repo ni. Salin fail skill (jangan jalankan installer yang ubah `~/.claude`).
> Catat sumber dan versi setiap skill dalam `skills-lock.json`. Buat PR supaya aku boleh semak.

Lepas tu semak PR dan merge. Sesi baru akan nampak skill tu secara automatik.

## Wajib

| Skill | Sumber | Guna untuk |
|---|---|---|
| HyperFrames (`hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`) | github.com/heygen-com/hyperframes (folder `skills/`) | Enjin utama: caption, kinetic text, overlay, transisi, muzik, render HTML → video |
| FFmpeg Skill | github.com/kajisho5/ffmpeg-skill (npm `ffmpeg-skill`) | Potong, trim, buang senyap & "erm", reframe 16:9 → 9:16, export, semak fail TikTok |
| Effects | github.com/Vibha-Ramprakash/claude-video-effects | 45 efek talking head yang ikut muka (zoom, spotlight, kad glass, iMessage pop-up, dll) |

## Pilihan

| Skill | Sumber | Guna untuk |
|---|---|---|
| Bang Motion | github.com/bangtutorial/bang-motion | Opener, promo, kinetic typography, explainer (dokumentasi dalam Bahasa Indonesia) |
| Lemo-Opuscar | github.com/lemomo-ai/lemo-opuscar | Filem pendek dilukis kod dalam ±66 gaya (cat air, ukiyo-e, satelit, teardown produk). Perlu ffmpeg 7+ |
| FilmCraft | github.com/storytold/filmcraft | Editor video: potong, susun klip, warna, mix bunyi, caption, export |
| PhotoCraft | github.com/storytold/photocraft | Editor gambar: layer, mask, buang latar, teks atas gambar |
| LightCraft | github.com/storytold/lightcraft | Betulkan cahaya dan warna gambar (exposure, warna, raw) |
| VectorCraft | github.com/storytold/vectorcraft | Lukis vector: ikon, anak panah, lencana, ilustrasi |
| EffectCraft | github.com/storytold/effectcraft | Compositing: keyframe, mask, animasi teks lanjutan |
| Blender | blender.org | Render prop 3D (logo, teks timbul, syiling, pin peta) bila video perlu elemen 3D |

Lima tool Craft ialah program (dipasang sebagai MCP server), bukan folder skill. Ia dibina dari kod sumber dengan
`cargo install`, boleh ambil hampir sejam kali pertama. Minta Claude pasang hanya bila perlu.

## Ikut style
| Style | Skill yang perlu | Skrip dalam repo |
|---|---|---|
| style avatar | HyperFrames (+ `media-use`), FFmpeg Skill | `scripts/avatar/` (potong pose, prep audio) |
| style break phone | HyperFrames (+ `hyperframes-registry`, `media-use`), FFmpeg Skill | `scripts/matte/` (ISNet), `scripts/breakphone/cut.py` |

Skrip Python perlukan: `pip install --break-system-packages numpy scipy pillow opencv-python-headless onnxruntime fonttools brotli`.

## Sebelum pasang mana-mana skill
- Semak sumbernya: siapa buat, lesen (MIT/Apache okey), bila last update.
- Jangan pasang skill dari link yang tak dikenali.
- Kunci versi (commit/versi) dalam `skills-lock.json` supaya hasil konsisten.
