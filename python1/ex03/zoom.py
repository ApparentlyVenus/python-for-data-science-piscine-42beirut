import matplotlib.pyplot as plt
import numpy as np

from load_image import ft_load


def zoom(pixels: np.ndarray) -> np.ndarray:
    """Return a 400x400 single channel crop of the image."""
    if pixels.shape[0] < 500 or pixels.shape[1] < 850:
        raise ValueError("image must be at least 850x500 pixels")
    return pixels[100:500, 450:850, 0:1]


def main():
    """Load animal.jpeg, zoom on it and display the result."""
    try:
        pixels = ft_load("animal.jpeg")
        if pixels is None:
            return
        print(pixels)
        zoomed = zoom(pixels)
        print(f"New shape after slicing: {zoomed.shape}")
        print(zoomed)
        plt.imshow(zoomed, cmap="gray")
        plt.show()
    except ValueError as error:
        print(f"{type(error).__name__}: {error}")
    except KeyboardInterrupt:
        print("\nInterrupted")


if __name__ == "__main__":
    main()
