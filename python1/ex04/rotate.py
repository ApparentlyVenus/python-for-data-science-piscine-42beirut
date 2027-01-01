import matplotlib.pyplot as plt
import numpy as np

from load_image import ft_load


def crop_square(pixels: np.ndarray) -> np.ndarray:
    """Return a 400x400 single channel crop of the image."""
    if pixels.shape[0] < 500 or pixels.shape[1] < 850:
        raise ValueError("image must be at least 850x500 pixels")
    return pixels[100:500, 450:850, 0:1]


def transpose(matrix: np.ndarray) -> np.ndarray:
    """Return the transpose of a 2D array, without using a library one."""
    rows, columns = matrix.shape
    result = np.zeros((columns, rows), dtype=matrix.dtype)
    for row in range(rows):
        for column in range(columns):
            result[column, row] = matrix[row, column]
    return result


def main():
    """Load animal.jpeg, crop a square, transpose it and display it."""
    try:
        pixels = ft_load("animal.jpeg")
        if pixels is None:
            return
        square = crop_square(pixels)
        print(f"The shape of image is: {square.shape}")
        print(square)
        rotated = transpose(square[:, :, 0])
        print(f"New shape after Transpose: {rotated.shape}")
        print(rotated)
        plt.imshow(rotated, cmap="gray")
        plt.show()
    except ValueError as error:
        print(f"{type(error).__name__}: {error}")
    except KeyboardInterrupt:
        print("\nInterrupted")


if __name__ == "__main__":
    main()
