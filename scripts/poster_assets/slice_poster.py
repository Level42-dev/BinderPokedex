#!/usr/bin/env python3
"""Export a finished poster as one printable image per binder card cell."""
from __future__ import annotations

import argparse
from collections.abc import Mapping
from pathlib import Path

from PIL import Image

try:
    from .layout import CARD_WIDTH_MM, Cell, build_image_layout
    from .poster_io import POSTER_ASSETS, poster_bundle
except ImportError:
    from layout import CARD_WIDTH_MM, Cell, build_image_layout
    from poster_io import POSTER_ASSETS, poster_bundle


ROOT = Path(__file__).resolve().parents[2]


def slice_poster(
    scope: str,
    source: Path,
    output_dir: Path | None = None,
    *,
    for_pdf: bool = False,
) -> list[Path]:
    """Crop the card areas and discard the physical binder gaps between them."""
    manifest = poster_bundle(
        scope,
        poster_assets=POSTER_ASSETS,
    ).manifest
    extensions = manifest.get("pdf", {}).get("card_right_gutter_extensions") if for_pdf else None
    paths = slice_artwork(
        source,
        manifest.get("layout", {}).get("name", "standard_3x3"),
        output_dir,
        right_gutter_extensions=extensions,
    )
    return [path for path in paths if path is not None]


def _include_right_gutter(
    image: Image.Image,
    card: Image.Image,
    cell: Cell,
    gutter_width: int,
    extension: Mapping,
) -> None:
    """Fit a small region of the source gutter into the card's right edge."""
    width = round(extension["width_mm"] * cell.width / CARD_WIDTH_MM)
    start_x = round(extension["start_x_ratio"] * cell.width)
    top, full_top, full_bottom, bottom = (
        round(ratio * cell.height) for ratio in extension["y_ratios"]
    )
    if not (
        0 < width <= gutter_width
        and 0 < start_x < cell.width
        and 0 < top < full_top < full_bottom < bottom < cell.height
    ):
        raise ValueError(f"Gutter extension exceeds crop bounds for r{cell.row}_c{cell.column}")

    source_left = cell.x + start_x
    source_right = cell.x + cell.width
    for start_y, end_y, start_width, end_width in (
        (top, full_top, 0, width),
        (full_top, full_bottom, width, width),
        (full_bottom, bottom, width, 0),
    ):
        source_top = cell.y + start_y
        source_bottom = cell.y + end_y
        patch = image.transform(
            (cell.width - start_x, end_y - start_y),
            Image.Transform.QUAD,
            (
                source_left, source_top,
                source_left, source_bottom,
                source_right + end_width, source_bottom,
                source_right + start_width, source_top,
            ),
            resample=Image.Resampling.BICUBIC,
        )
        card.paste(patch, (start_x, start_y))


def slice_artwork(
    source: Path,
    layout_name: str,
    output_dir: Path | None = None,
    *,
    skip: frozenset[tuple[int, int]] = frozenset(),
    right_gutter_extensions: Mapping[str, Mapping] | None = None,
) -> list[Path | None]:
    """Crop a row-major physical layout, leaving skipped slots empty."""
    with Image.open(source) as loaded:
        source_dpi = loaded.info.get("dpi")
        image = loaded.convert("RGB")
    layout = build_image_layout(
        layout_name,
        width_px=image.width,
        height_px=image.height,
        dpi=source_dpi,
    )

    extensions = right_gutter_extensions if right_gutter_extensions is not None else {}
    if not isinstance(extensions, Mapping):
        raise ValueError("card_right_gutter_extensions must map card positions to regions")
    positions = {
        f"r{row}_c{column}": layout.cell(row, column)
        for row in range(1, layout.rows + 1)
        for column in range(1, layout.columns + 1)
    }
    unknown_positions = extensions.keys() - positions.keys()
    if unknown_positions:
        raise ValueError(f"Unknown card crop positions: {sorted(unknown_positions)}")

    target_dir = output_dir or source.with_name(f"{source.stem}_cards")
    target_dir.mkdir(parents=True, exist_ok=True)
    for stale_path in target_dir.glob("card_r*_c*.png"):
        stale_path.unlink()
    outputs: list[Path | None] = []
    for position, cell in positions.items():
        if (cell.row, cell.column) in skip:
            outputs.append(None)
            continue
        card = image.crop((cell.x, cell.y, cell.x + cell.width, cell.y + cell.height))
        if position in extensions:
            gutter_width = (
                layout.gap_widths_px[cell.column - 1] if cell.column < layout.columns else 0
            )
            _include_right_gutter(image, card, cell, gutter_width, extensions[position])
        path = target_dir / f"card_{position}.png"
        save_options = {"format": "PNG", "optimize": True}
        if source_dpi:
            save_options["dpi"] = source_dpi
        card.save(path, **save_options)
        outputs.append(path)
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", default="Base1")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args()
    outputs = slice_poster(args.scope, args.input, args.output_dir)
    print(f"Wrote {len(outputs)} card images to {outputs[0].parent}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
