"""Cerita pendek untuk animasi AI (make.fun).

Satu cerita, Bahasa Indonesia, 715 karakter. Menulisnya ke
/output/entry.txt (atau $MAKEFUN_OUTPUT_DIR di luar grader).

Ceritanya: Mbah Karso, tukang becak tua, mengayuh becaknya mundur
setiap subuh — bukan mundur ke gang, melainkan mundur ke waktu —
sampai ke 1978, pagi istrinya naik becak ke stasiun dan tak pernah
pulang. Ia tidak turun dari becak; ia hanya menatap. Besok subuh
ia akan mengayuh lagi.

Deterministik: teksnya tetap, tanpa acak, tanpa jaringan, tanpa
input; dua kali jalan menulis byte yang sama.
"""

import os

STORY = (
    "Setiap subuh, sebelum azan, Mbah Karso mengayuh becaknya mundur. "
    "Pedalnya berputar terbalik, roda menggesek aspal ke belakang, dan "
    "jalanan ikut mundur: warung yang baru tutup membuka lagi pintunya, "
    "asap bakso tersedot kembali ke dalam panci, matahari merangkak "
    "turun ke ujung gang.\n"
    "\n"
    "Dulu, di tikungan ini, istrinya naik becak ke stasiun dan tak pernah "
    "pulang. Karso mengayuh sampai lututnya bergetar, sampai jarum jam "
    "tangannya berputar mundur ke 1978.\n"
    "\n"
    "Di sana, di depan los pasar, istrinya masih berdiri \u2014 muda, "
    "memegang keranjang sayur, melambai padanya.\n"
    "\n"
    "Karso berhenti. Ia tidak turun. Ia hanya menatap, sampai kakinya "
    "tak kuat lagi, dan pagi menariknya pulang ke hari ini.\n"
    "\n"
    "Besok subuh, ia akan mengayuh lagi."
)


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt: {len(text)} chars")


if __name__ == "__main__":
    main()
