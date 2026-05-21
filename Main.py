from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    import pymupdf as fitz
except ModuleNotFoundError:
    try:
        import fitz  # type: ignore[no-redef]
    except ModuleNotFoundError as exc:
        raise SystemExit(
            "PyMuPDF is not installed for the current Python interpreter. "
            "Install it with: python -m pip install PyMuPDF"
        ) from exc


def convert_first_page(pdf_path: Path, output_path: Path | None = None, dpi: int = 200) -> Path:
    """Convert the first page of a PDF file to a PNG image and return the output path."""
    if not pdf_path.exists():
        raise FileNotFoundError(f"File not found: {pdf_path}")
    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError(f"Not a PDF file: {pdf_path}")

    if output_path is None:
        output_path = pdf_path.with_suffix(".png")

    with fitz.open(pdf_path) as doc:
        if doc.page_count < 1:
            raise ValueError("PDF has no pages")

        page = doc.load_page(0)
        pix = page.get_pixmap(dpi=dpi)
        pix.save(output_path)

    return output_path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convert the first page of a PDF file to PNG."
    )
    parser.add_argument("pdf", help="Path to the input PDF file")
    parser.add_argument(
        "-o",
        "--output",
        help="Output PNG path (default: same folder/name as PDF)",
    )
    parser.add_argument(
        "--dpi",
        type=int,
        default=200,
        help="Output image DPI (default: 200)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    pdf_path = Path(args.pdf).expanduser().resolve()
    output_path = Path(args.output).expanduser().resolve() if args.output else None

    if args.dpi <= 0:
        print("Error: --dpi must be a positive integer.", file=sys.stderr)
        return 2

    try:
        result = convert_first_page(pdf_path, output_path=output_path, dpi=args.dpi)
    except Exception as exc:  # Keep user-facing CLI errors concise.
        print(f"Conversion failed: {exc}", file=sys.stderr)
        return 1

    print(f"Created: {result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
