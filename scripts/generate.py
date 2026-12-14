import csv
import gzip
import json
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path, PurePath


PACKEDJOYO_DEST = Path("data/packedjoyo.zip")

kanji_characters = []


with open("data/joyo-kanji-code-u.csv", encoding="utf-8") as file:
    reader = csv.reader(
        line for line in file
        if not line.startswith("#")
    )

    for row in reader:
        if not row:
            continue

        kanji_characters.append({
            "kanji": row[0],
            "jis_x_0213": row[1],
            "jis_gl": row[2],
            "euc_jis_2004": row[3],
            "shift_jis_2004": row[4],
            "unicode": row[5],
        })

    joyo_kanji = {
        character["kanji"]
        for character in kanji_characters
    }


kanji_examples = []


with gzip.open("data/JMdict_e.gz", "rb") as file:
    for event, entry in ET.iterparse(file, events=("end",)):
        if entry.tag != "entry":
            continue

        kanji_forms = [
            element.findtext("keb")
            for element in entry.findall("k_ele")
        ]

        readings = [
            element.findtext("reb")
            for element in entry.findall("r_ele")
        ]

        associated_kanji = set()

        for form in kanji_forms:
            associated_kanji.update(set(form) & joyo_kanji)

        if associated_kanji:
            meanings = [
                [
                    gloss.text
                    for gloss in sense.findall("gloss")
                    if gloss.text
                ]
                for sense in entry.findall("sense")
            ]

            kanji_examples.append({
                "word": kanji_forms[0],
                "kanji": sorted(associated_kanji),
                "readings": readings,
                "meanings": meanings,
            })

        entry.clear()


data = {
    "kanji_characters": kanji_characters,
    "kanji_examples": kanji_examples,
}


with zipfile.ZipFile(
    file=PACKEDJOYO_DEST,
    mode="w",
    compression=zipfile.ZIP_DEFLATED,
    compresslevel=6
) as packedjoyo_f:
    with packedjoyo_f.open("data.json", "w") as file:
        file.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))

    with zipfile.ZipFile("data/kanjigif.zip", "r", metadata_encoding="utf-8") as kanjigif_f:
        for item in kanjigif_f.infolist():
            if not item.filename.startswith("kanji.gif-v1.2.0/kanji/gif/150x150/") and \
                not item.filename.startswith("kanji.gif-v1.2.0/kanji/static/150x150/"):
                continue

            if item.is_dir():
                continue

            path = PurePath(item.filename)

            with kanjigif_f.open(item, "r") as file:
                file_content = file.read()

            with packedjoyo_f.open(f"kanji/{path.parent.parent.name}/{path.name}", "w") as file:
                file.write(file_content)


print("Generated the packedjoyo:", str(PACKEDJOYO_DEST.absolute()))
