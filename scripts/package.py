"""Build a small, repeatable CLI source ZIP without local media or caches."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def main():
    root = Path(__file__).resolve().parents[1]
    files = [
        "LICENSE",
        "README.md",
        "requirements.txt",
        "autoclip/__init__.py",
        "autoclip/main.py",
        "autoclip/cutters/__init__.py",
        "autoclip/cutters/scene_cut.py",
        "autoclip/utils/__init__.py",
        "autoclip/utils/ffmpeg_export.py",
    ]
    output = root / "dist/autoclip-source.zip"
    output.parent.mkdir(exist_ok=True)
    with ZipFile(output, "w") as archive:
        for name in files:
            info = ZipInfo("autoclip/" + name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            content = (root / name).read_bytes().replace(b"\r\n", b"\n")
            archive.writestr(info, content, compress_type=ZIP_DEFLATED, compresslevel=9)
    print(output)


if __name__ == "__main__":
    main()
