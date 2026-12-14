from pathlib import Path
from urllib.request import urlopen


KANJIGIF_URL = "https://github.com/jcsirot/kanji.gif/releases/download/v1.2.0/kanjigif-v1.2.0.zip"
JMDICT_E_URL = "https://ftp.edrdg.org/pub/Nihongo/JMdict_e.gz"

DATA_DIR = Path("data")
KANJIGIF_DEST = DATA_DIR / "kanjigif.zip"
JMDICT_E_DEST = DATA_DIR / "JMdict_e.gz"

DATA_DIR.mkdir(parents=True, exist_ok=True)


def show_progress(downloaded: int, total: int | None) -> None:
    if total is None:
        print(f"\r  Downloaded: {downloaded:,} bytes", end="")
        return

    percentage = downloaded / total * 100

    print(
        f"\r  Downloaded: {downloaded:,} / {total:,} bytes "
        f"({percentage:.1f}%)",
        end="",
    )


def download(url: str, destination: Path) -> None:
    print(url)

    if destination.is_file():
        print(f"  Already exists at", str(destination.absolute()))
        return

    with urlopen(url, timeout=30) as response:
        with destination.open("wb") as file:
            total = response.headers.get("Content-Length")
            total_size = int(total) if total is not None else None

            downloaded = 0

            while chunk := response.read(8192):
                file.write(chunk)
                downloaded += len(chunk)

                show_progress(downloaded, total_size)

    print()
    print("  Saved to", str(destination.absolute()))


download(KANJIGIF_URL, KANJIGIF_DEST)
download(JMDICT_E_URL, JMDICT_E_DEST)
