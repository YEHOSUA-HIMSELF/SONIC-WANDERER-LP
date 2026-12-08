"""Lays out the two whole-record ZIPs (WAV and MP3) from tracks/, with readable names inside."""
import os, zipfile, sys
TRACKS = [
    ("A1", "IN-ETERNAL-LOVE", "IN ETERNAL LOVE"),
    ("A2", "THIS-IS-THE-SECOND-EXTENDED-MIX", "THIS IS THE SECOND (Extended Mix)"),
    ("A3", "SALUTATION", "SALUTATION"),
    ("A4", "RESURRECT", "RESURRECT"),
    ("B5", "RURSUS-ADSUM", "RURSUS ADSUM"),
    ("B6", "KING-YOD-SHIN-WAV-RADIO-EDITION", "KING YOD SHIN WAV (Radio Edition)"),
    ("B7", "AHAM-ATMA", "AHAM ATMA [10.20]"),
    ("B8", "SVAYAM-BHAGAVAN", "SVAYAM BHAGAVAN"),
]
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for fmt in ("wav", "mp3"):
    folder = f"YEHOSUA HIMSELF - SONIC WANDERER LP ({fmt.upper()})"
    path = os.path.join(out, f"YEHOSUA-HIMSELF_SONIC-WANDERER-LP_{fmt.upper()}.zip")
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_STORED, allowZip64=True) as z:
        for i, (pos, slug, title) in enumerate(TRACKS, 1):
            src = f"tracks/YEHOSUA-HIMSELF_SONIC-WANDERER_{pos}_{slug}.{fmt}"
            z.write(src, f"{folder}/{i:02d} {pos} {title}.{fmt}")
        z.write("cover.jpg", f"{folder}/cover.jpg")
    print(path, os.path.getsize(path))
