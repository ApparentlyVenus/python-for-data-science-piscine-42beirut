import numpy as np
from PIL import Image


def ft_load(path: str) -> np.ndarray | None:
    """Load a JPG/JPEG image, print its shape and return its RGB pixels."""
    try:
        if not isinstance(path, str):
            raise TypeError("path must be a string")
        with Image.open(path) as image:
            if image.format not in ("JPEG", "MPO"):
                raise ValueError("only JPG and JPEG are supported")
            pixels = np.array(image.convert("RGB"))
        print(f"The shape of image is: {pixels.shape}")
        return pixels
    except (OSError, TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
        return None
