import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """Load a csv file into a dataset"""
    try:
        if not isinstance(path, str):
            raise TypeError("path must be a string")
        if not path.lower().endswith(".csv"):
            raise TypeError("file must be a .csv")
        dt = pd.read_csv(path)
        print(f"Loading dataset of dimensions {dt.shape}")
        return dt
    except (OSError, TypeError, ValueError) as e:
        print(f"{type(e).__name__}: {e}")
        return None
