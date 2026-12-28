import os
import time


def ft_tqdm(lst: range) -> None:
    """Yield items from lst while drawing a tqdm-like progress
     bar on stderr."""
    try:
        cols = os.get_terminal_size(2).columns
    except OSError:
        cols = 80
    total = len(lst)
    start = time.time()
    for i, item in enumerate(lst, 1):
        yield item
        elapsed = time.time() - start
        rate = i / elapsed if elapsed > 0 else 0
        eta = (total - i) / rate if rate > 0 else 0
        pct = int(i / total * 100)
        left = f"{pct:3d}%|"
        right = (f"| {i}/{total} "
                 f"[{int(elapsed):02d}:{int(elapsed)%60:02d}"
                 f"<{int(eta):02d}:{int(eta)%60:02d}, "
                 f"{rate:.2f}it/s]")
        width = cols - len(left) - len(right) - 1
        fill = int(i / total * width)
        if fill >= width:
            bar = "=" * (width - 1) + ">"
        elif fill == 0:
            bar = ">" + " " * (width - 1)
        else:
            bar = "=" * (fill - 1) + ">" + " " * (width - fill)
        os.write(2, f"\r{left}{bar}{right}".encode())
