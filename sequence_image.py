from __future__ import annotations
import numpy as np
from PIL import Image
import matplotlib.cm as cm
import matplotlib
from datetime import datetime
from zoneinfo import ZoneInfo  # Python 3.9+
import time

def make_shuffle_art(
    n: int = 93,
    palette: str = "viridis",
    seed: int | None = None,
    pixel_size: int = 12,
    out_path: str = "shuffle_art.png",
):
    """
    Create an n×n image from n random shuffles of 1..n.
    Each number maps to a color chosen from a palette, then randomly permuted.

    Params
    ------
    n : size of the square matrix (also the domain of numbers 1..n)
    palette : any Matplotlib colormap name (e.g., 'viridis','plasma','magma',
              'cividis','turbo','twilight','Spectral','Set3','tab20','Paired', etc.)
    seed : set for reproducibility (affects shuffles and the palette permutation)
    pixel_size : scale factor for each matrix cell (1 = 1 pixel)
    out_path : file path for the output PNG

    Returns
    -------
    img (PIL.Image.Image), mat (np.ndarray[int]), colors (np.ndarray[float RGB])
    """
    rng = np.random.default_rng(seed)

    # --- 1) Build n×n matrix of permutations ---
    mat = np.empty((n, n), dtype=np.int16)
    base = np.arange(1, n + 1, dtype=np.int16)
    for i in range(n):
        rng.shuffle(base)          # in-place shuffle of 1..n
        mat[i] = base.copy()       # store this permutation as row i

    # --- 2) Create a color table of length n from the chosen palette ---
    # Using a colormap with n discrete steps; then randomly permute colors so the
    # number->color mapping is itself randomized (your “another random position from a palette”).
    try:
        cmap = cm.get_cmap(palette, n)
    except ValueError as e:
        raise ValueError(
            f"Unknown palette '{palette}'. Try one of: {sorted(matplotlib.colormaps)[:20]} ..."
        ) from e

    colors = np.array([cmap(i)[:3] for i in range(n)], dtype=float)  # n×3 (RGB in 0..1)
    rng.shuffle(colors)  # random palette indexing

    # --- 3) Paint the image by indexing the color table with the matrix values ---
    idx = mat - 1                                # numbers 1..n -> indices 0..n-1
    img_small = (colors[idx] * 255).astype(np.uint8)  # shape (n, n, 3)

    # --- 4) Scale up for visibility and save ---
    img = Image.fromarray(img_small, mode="RGB")
    if pixel_size > 1:
        img = img.resize((n * pixel_size, n * pixel_size), resample=Image.NEAREST)

    img.save(out_path)
    return img, mat, colors


if __name__ == "__main__":
    n = 93
    palette = "Spectral" # twilight
    seed = 42
    pixel_size = 16

    # Time-based seed (nanoseconds) → robust NumPy SeedSequence
    seed_value = time.time_ns()
    seed = np.random.SeedSequence(seed_value)

    # Timestamp in your local timezone (Europe/Madrid). Use %f for microseconds if needed.
    ts = datetime.now(ZoneInfo("Europe/Madrid")).strftime("%Y%m%d_%H%M%S")
    out_path = f"shuffle_art_{n}_{palette}_{ts}.png"

    make_shuffle_art(
        n=n,
        palette=palette,
        seed=seed,
        pixel_size=pixel_size,
        out_path=out_path,
    )
