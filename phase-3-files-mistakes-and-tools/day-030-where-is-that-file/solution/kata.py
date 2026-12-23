from pathlib import Path


def backup_path(path):
    """Return the path for a copy next to the file: papers/box.txt gives papers/box-backup.txt.

    `path` may be a text or a Path. No file is made.
    """
    path = Path(path)
    return path.with_name(f"{path.stem}-backup{path.suffix}")
