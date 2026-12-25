"""Print one complete UTF-8 page from a bundled writing reference."""
import argparse
from pathlib import Path
import re
import sys
from typing import NamedTuple


REFERENCES = Path(__file__).resolve().parents[1] / "references"
MAX_BYTES = 6500


class Page(NamedTuple):
    first: int
    last: int
    body: bytes


def references() -> dict[str, Path]:
    """Only exact short names from the package can select a file."""
    if REFERENCES.is_symlink() or not REFERENCES.is_dir():
        raise ValueError("expected a bundled references directory")
    return {
        path.stem: path
        for path in sorted(REFERENCES.iterdir())
        if re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*\.md", path.name)
        and not path.is_symlink() and path.is_file()
    }


def paginate(data: bytes) -> list[Page]:
    """Keep original line endings and count UTF-8 bytes, including newlines."""
    if not data:
        raise ValueError("empty reference")
    data.decode("utf-8")
    pages = []
    first = 1
    body = bytearray()
    for number, line in enumerate(data.splitlines(keepends=True), 1):
        if len(line) > MAX_BYTES:
            raise ValueError(f"line {number} exceeds {MAX_BYTES} bytes")
        if len(body) + len(line) > MAX_BYTES:
            pages.append(Page(first, number - 1, bytes(body)))
            body.clear()
            first = number
        body.extend(line)
    pages.append(Page(first, number, bytes(body)))
    return pages


def read_page(name: str, page: int = 1) -> bytes:
    path = references().get(name)
    if path is None:
        raise ValueError("unknown reference. Use --list to see valid names")
    pages = paginate(path.read_bytes())
    if not 1 <= page <= len(pages):
        raise ValueError(f"page must be between 1 and {len(pages)}")
    first, last, body = pages[page - 1]
    header = f"[{name} | page {page}/{len(pages)} | lines {first}-{last}]\n"
    footer = f"[END {name}]" if page == len(pages) else f"[NEXT {name} {page + 1}]"
    separator = b"" if body.endswith(b"\n") else b"\n"
    return header.encode() + body + separator + footer.encode() + b"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--list", action="store_true", help="list bundled reference names")
    parser.add_argument("name", nargs="?", help="short name, e.g. style-charter")
    parser.add_argument("page", nargs="?", type=int, default=1, help="page number (default 1)")
    args = parser.parse_args()
    try:
        if args.list:
            if args.name is not None:
                parser.error("--list takes no arguments")
            print("\n".join(references()))
        elif args.name is None:
            parser.error("provide a reference name or --list")
        else:
            sys.stdout.buffer.write(read_page(args.name, args.page))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
