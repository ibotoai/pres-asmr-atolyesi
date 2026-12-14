"""Simülasyonu farklı tohumlarla çalıştırıp her ezmede kaç top ezildiğini listeler.
  python scripts/tohum_ara.py 1 12
İyi tohum: ilk ezmeler boş değil (her ezmede en az 1 top) ve sayılar hep artıyor.
En son çalışan tohumun verisi veri/ klasöründe kalır; seçtiğin tohumla sim.py'yi yeniden çalıştır."""
import re
import subprocess
import sys
from pathlib import Path

bas, son = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1, 12)
sim = Path(__file__).parent / "sim.py"
for tohum in range(bas, son + 1):
    out = subprocess.run([sys.executable, str(sim), str(tohum)], capture_output=True, text=True).stdout
    sayilar = [int(x) for x in re.findall(r"'sayi': (\d+)", out)]
    bos = sum(1 for s in sayilar if s == 0)
    artan = all(b >= a for a, b in zip(sayilar, sayilar[1:]))
    not_ = "iyi" if sayilar and bos == 0 and artan else ("bos ezme var" if bos else "sayilar dusuyor")
    print(f"tohum {tohum:3d}  ezilen {sayilar}  {not_}")
