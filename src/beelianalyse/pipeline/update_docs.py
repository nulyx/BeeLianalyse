"""docs/sonuclar/ içindeki dosyaları results/ altındaki güncel hâlleriyle yeniler.

Hangi dosyaların belgelerde kullanıldığını docs/sonuclar/ klasörünün kendisi belirler.
"""

from __future__ import annotations

import shutil
from pathlib import Path

from ..paths import DOC_RESULTS_DIR, RESULTS_DIR


def update_docs(results: Path = RESULTS_DIR, docs: Path = DOC_RESULTS_DIR) -> int:
    """Kopyalanan dosya sayısını döndürür; eksik dosya varsa hiçbir şeyi değiştirmez."""
    names = [p.relative_to(docs) for p in sorted(docs.rglob("*")) if p.is_file()]
    missing = [str(n) for n in names if not (results / n).is_file()]
    if missing:
        raise FileNotFoundError(f"{results} altında eksik: {', '.join(missing)}")
    for name in names:
        shutil.copyfile(results / name, docs / name)
    return len(names)


if __name__ == "__main__":
    print(f"{update_docs()} dosya güncellendi: {DOC_RESULTS_DIR}")
