from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[2]
archive_path = ROOT / "задания" / "последнее.zip"

if not archive_path.exists():
    raise SystemExit("Не найден архив методических материалов: " + str(archive_path))

with zipfile.ZipFile(archive_path) as archive:
    names = archive.namelist()
    print("СОДЕРЖИМОЕ АРХИВА ПОСЛЕДНЕЕ.ZIP:")
    for name in names:
        info = archive.getinfo(name)
        print(f"{name} ({info.file_size} bytes)")
    text_files = [name for name in names if name.lower().endswith(".txt")]
    if not text_files:
        print("Текстовых файлов с дополнительными ограничениями внутри архива нет.")
    for name in text_files:
        raw = archive.read(name)
        print("\n" + "=" * 72)
        print("ТЕКСТОВОЕ ОГРАНИЧЕНИЕ:", name)
        print("=" * 72)
        print(raw.decode("utf-8-sig", errors="replace")[:12000])
