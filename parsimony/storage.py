"""Large data files are committed gzipped (``name.json.gz``) to keep checkouts small.

Readers accept the plain name and fall back to the ``.gz`` file; hashes are always of the decompressed bytes,
so recorded checksums do not depend on how a file is stored.
"""
import gzip
from pathlib import Path


PACKED = ('.json.gz', '.jsonl.gz')


def resolve(path):
    path = Path(path)
    if path.exists() or path.name.endswith(PACKED):
        return path
    packed = path.with_name(path.name + '.gz')
    return packed if packed.exists() else path


def read_bytes(path):
    path = resolve(path)
    raw = path.read_bytes()
    return gzip.decompress(raw) if path.name.endswith(PACKED) else raw  # other .gz files (archives) stay as they are


def read_text(path):
    return read_bytes(path).decode('utf-8')


def exists(path):
    return resolve(path).exists()


def claim(path):
    """Refuse to write ``path`` plain when its gzipped copy exists: readers would then see both."""
    path = Path(path)
    packed = path.with_name(path.name + '.gz')
    if not path.name.endswith(PACKED) and packed.exists():
        raise FileExistsError(f'{packed} exists; write to another path or remove it first')
    return path


def compress(data):
    """Reproducible gzip: fixed mtime, so rewriting unchanged data leaves git clean."""
    return gzip.compress(data, compresslevel=9, mtime=0)


def write_text(path, text):
    """Write ``text``, gzipped when the target is named .gz or only a .gz copy exists. Returns the path written."""
    path = Path(path)
    packed = path if path.name.endswith(PACKED) else path.with_name(path.name + '.gz')
    if path.name.endswith(PACKED) or (not path.exists() and packed.exists()):
        packed.write_bytes(compress(text.encode('utf-8')))
        return packed
    path.write_text(text, encoding='utf-8')
    return path
