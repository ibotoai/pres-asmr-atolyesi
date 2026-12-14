"""Kareleri paralel çizip ffmpeg ile Instagram'a hazır MP4 yazar.
  python scripts/render.py cikti/pres.mp4 [--ses veri/ses.wav] [--calisan 8] [--onizleme]
Önce sim.py ve ses.py çalışmış olmalı (veri/sim.npz, veri/olaylar.json, veri/ses.wav)."""
import argparse
import os
import subprocess
import sys
import time
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

_kurgu = None


def _hazirla():
    global _kurgu
    import kurgu
    _kurgu = kurgu


def _ciz(i):
    return _kurgu.kare(i).convert("RGB").tobytes()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("cikti")
    p.add_argument("--ses", default="veri/ses.wav")
    p.add_argument("--calisan", type=int, default=max(1, min(12, (os.cpu_count() or 4) - 2)))
    p.add_argument("--onizleme", action="store_true", help="hızlı ve büyük dosya; paylaşım için kullanma")
    a = p.parse_args()

    from ortak import W, H, FPS, N_KARE
    Path(a.cikti).parent.mkdir(parents=True, exist_ok=True)
    kodlama = (["-preset", "veryfast", "-crf", "22"] if a.onizleme else ["-preset", "slow", "-crf", "16"])
    ses_var = Path(a.ses).exists()
    kom = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-"]
    if ses_var:
        kom += ["-i", a.ses]
    kom += ["-c:v", "libx264", *kodlama, "-profile:v", "high", "-pix_fmt", "yuv420p",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
            "-movflags", "+faststart"]
    if ses_var:
        kom += ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest"]
    kom.append(a.cikti)
    if not ses_var:
        print("UYARI: ses dosyası yok, video sessiz yazılıyor:", a.ses)

    t0 = time.time()
    ff = subprocess.Popen(kom, stdin=subprocess.PIPE)
    with Pool(a.calisan, initializer=_hazirla) as havuz:
        for k, veri in enumerate(havuz.imap(_ciz, range(N_KARE), chunksize=4)):
            ff.stdin.write(veri)
            if k % 120 == 0:
                print(f"kare {k}/{N_KARE}  {time.time() - t0:.0f} sn", flush=True)
    ff.stdin.close()
    if ff.wait() != 0:
        sys.exit("ffmpeg hata verdi")
    mb = Path(a.cikti).stat().st_size / 1e6
    print(f"OK {N_KARE} kare, {time.time() - t0:.0f} sn, {mb:.1f} MB -> {a.cikti}")


if __name__ == "__main__":
    main()
