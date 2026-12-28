# gezgin-proje-yolu

**BACKDATED**: her takvim günü için, o günde geçmişe doğru giderek neler yaşandığını anlatan İngilizce YouTube videoları.

## Klasörler
- `01-01/`: 1 Ocak bölümünün altyazısı ve kapağı, kanalın profil resmi ve banner'ı
- `motor/`: bölümü üreten kod, metin, seslendirme kayıtları, yazı tipleri ve resimler

Videolar (GitHub'ın 100 MB dosya sınırını aşıyor), ses miksi, indirilen filmler, ses modeli ve kurulu paketler depoda yok.

## Üretim sırası (`motor/` içinde)
1. `ch/script.json`: anlatım metni. `ch/tts.py bm_george`: seslendirme (Kokoro; `kokoro-v1.0.onnx` ve `voices-v1.0.bin` `motor/` içine konur)
2. `ch/plan.js`: zamanlama. `ch/mix.py`: ses miksi (`mix.wav`)
3. `shots.py`: çekim listesi, `rem/src/data.json` üretir
4. `cut.py`: arşiv filmlerini keser (`rem/public/c/`). `ch/render.js` (`clips` kipi): çizim sahneleri (`rem/public/k/`). `rw.py`: yıl geri sarma klipleri
5. `rem/r.mjs`: Remotion ile render. `rem/patch.py` ve `splice.py`: düzeltilen çekimleri yerine koyup son videoyu yazar
6. `fs.py`, `ce.py`, `sheet.sh`: kontrol kareleri

`npm install` hem `ch/` hem `rem/` içinde çalıştırılır; `ffmpeg` ve Chromium gerekir. `rem/r.mjs` Chromium'u `/opt/pw-browsers/chromium` yolunda arar.

## Film kaynakları
Çoğunu `py/dl.py` indirir. Onun dışındakiler (archive.org kimliği → dosya):
- `computer_and_manned_space_flight` → `clip/nasa.mp4`
- `208-un-163` → `clip/prag45.mp4`
- `capsca_00004` (`_r01_access.HD.mp4`) → `clip/pal1.mp4`
- `youtube-6-hYSBghEn0` (mkv) → `clip/ceres.mkv` (CC-BY 3.0, NASA/JPL-Caltech/UCLA/MPS/DLR/IDA)
- `gov.usmint.money` (`gov.usmint.money.story.mpeg`, 640–740 MB aralığı) → `clip/usm.mp4`
- `loc-film-00694367-emigrants-i-e-immigrants-landing-at-ellis-island` → `img/ellis.mp4`
- `abraham-lincoln-1930` ve `LC-58979`: `cut.py` doğrudan adresten okur
