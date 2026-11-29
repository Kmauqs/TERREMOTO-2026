"""Digitize and compile the response spectra in INGEOMINAS figures 6.5 and 6.13."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (
    ROOT
    / "SGC-Data"
    / "Historicos"
    / "1999-01-25"
    / "2.Modelacion dinamica subsuelo Armenia-CAPITULO26.pdf"
)
OUTPUT = ROOT / "docs" / "historicos" / "espectros_1999_ingeominas_compilados.png"

# Pixel bounds at 2x render scale: (left, top, right, bottom) of each graph's grid.
GRAPHS = {
    "6.5 EW": (11, (407, 343, 1072, 665), 2.8),
    "6.5 NS": (11, (397, 1016, 1071, 1321), 2.8),
    "6.13 EW": (22, (282, 193, 834, 475), 2.6),
    "6.13 NS": (22, (289, 683, 834, 956), 2.8),
}
COLORS = {
    "registro": (0, 0, 128),
    "deconvolucion": (0, 128, 0),
    "roca_35": (255, 0, 255),
    "suelo_modelo": (51, 204, 204),
}


def digitize(
    image: np.ndarray,
    bounds: tuple[int, int, int, int],
    maximum_sa: float,
    color: tuple[int, int, int],
) -> tuple[np.ndarray, np.ndarray]:
    left, top, right, bottom = bounds
    region = image[top : bottom + 1, left : right + 1].astype(np.float32)
    distance = np.sqrt(np.sum((region - np.asarray(color, dtype=np.float32)) ** 2, axis=2))
    mask = distance <= 72

    periods: list[float] = []
    sa: list[float] = []
    for column in range(mask.shape[1]):
        rows = np.flatnonzero(mask[:, column])
        if not len(rows):
            continue
        x = column / (mask.shape[1] - 1) * 2.0
        y = (bottom - (top + float(np.median(rows)))) / (bottom - top) * maximum_sa
        periods.append(x)
        sa.append(y)
    if len(periods) < 10:
        raise ValueError(f"Too few digitized points for curve color {color}")
    return np.asarray(periods), np.asarray(sa)


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"Source report not found: {SOURCE}")
    document = pymupdf.open(SOURCE)
    rendered = {}
    for page_number in (11, 22):
        pixmap = document[page_number].get_pixmap(matrix=pymupdf.Matrix(2.2, 2.2), alpha=False)
        rendered[page_number] = np.frombuffer(pixmap.samples, dtype=np.uint8).reshape(
            pixmap.height, pixmap.width, 3
        )

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.4), sharey=True, constrained_layout=True)
    labels = {
        ("6.5", "registro"): ("Suelo (registro)", "#1261a0", "-"),
        ("6.5", "deconvolucion"): ("Roca (deconvolucion)", "#138a56", "-"),
        ("6.13", "registro"): ("Suelo (registro)", "#1261a0", "--"),
        ("6.13", "deconvolucion"): ("Roca (deconvolucion)", "#138a56", "--"),
        ("6.13", "roca_35"): ("Roca (escalada al 35 %)", "#c02680", "--"),
        ("6.13", "suelo_modelo"): ("Suelo (modelo)", "#008b9a", "--"),
    }
    for graph, (page_number, bounds, maximum_sa) in GRAPHS.items():
        figure_number, component = graph.split()
        ax = axes[0 if component == "EW" else 1]
        for curve in (("registro", "deconvolucion") if figure_number == "6.5" else COLORS):
            x, y = digitize(rendered[page_number], bounds, maximum_sa, COLORS[curve])
            label, color, linestyle = labels[(figure_number, curve)]
            ax.plot(x, y, color=color, linestyle=linestyle, linewidth=1.35, label=f"{label} — fig. {figure_number}")

    for ax, component in zip(axes, ("EW", "NS")):
        ax.set_title(f"Componente {component}")
        ax.set_xlabel("Periodo (s)")
        ax.set_xlim(0, 2)
        ax.set_ylim(bottom=0)
        ax.grid(True, color="#cbd5e1", linewidth=0.6)
        ax.legend(fontsize=7, loc="upper right")
    axes[0].set_ylabel("Sa (%g), según el rótulo original")
    fig.suptitle("Espectros de respuesta — sismo del Quindío (1999)")
    fig.text(
        0.5,
        -0.02,
        "Digitalización aproximada de las figuras 6.5 (p. 12) y 6.13 (p. 23), INGEOMINAS. "
        "Curvas punteadas: figura 6.13, análisis escalado al 35 %.",
        ha="center",
        fontsize=8,
    )
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
