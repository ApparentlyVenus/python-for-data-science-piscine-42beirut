import matplotlib.pyplot as plt
import numpy as np


def check_image(array: np.ndarray):
    """Raise if array is not an RGB image."""
    if not isinstance(array, np.ndarray):
        raise TypeError("expected a numpy array")
    if array.ndim != 3 or array.shape[2] != 3 or array.dtype != np.uint8:
        raise ValueError("expected an RGB uint8 image")


def show(image: np.ndarray, title: str):
    """Display an image with a title."""
    plt.imshow(image)
    plt.title(title)
    plt.show()


def ft_invert(array) -> np.ndarray | None:
    """Inverts the color of the image received."""
    try:
        check_image(array)
        result = 255 - array
        show(result, "Invert")
        return result
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
        return None


def ft_red(array) -> np.ndarray | None:
    """Keeps only the red channel of the image received."""
    try:
        check_image(array)
        result = array * np.array([1, 0, 0], dtype=np.uint8)
        show(result, "Red")
        return result
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
        return None


def ft_green(array) -> np.ndarray | None:
    """Keeps only the green channel of the image received."""
    try:
        check_image(array)
        result = array.copy()
        result[:, :, 0] = array[:, :, 0] - array[:, :, 0]
        result[:, :, 2] = array[:, :, 2] - array[:, :, 2]
        show(result, "Green")
        return result
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
        return None


def ft_blue(array) -> np.ndarray | None:
    """Keeps only the blue channel of the image received."""
    try:
        check_image(array)
        result = np.zeros_like(array)
        result[:, :, 2] = array[:, :, 2]
        show(result, "Blue")
        return result
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
        return None


def ft_grey(array) -> np.ndarray | None:
    """Turns the image received into shades of grey."""
    try:
        check_image(array)
        result = array.copy()
        result[:] = np.mean(array, axis=2, keepdims=True)
        show(result, "Grey")
        return result
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
        return None
