class calculator:
    """The calculator class representation"""

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        """Dot product of 2 vectors"""
        try:
            result = sum(a * b for a, b in zip(V1, V2, strict=True))
            print(f"Dot product is: {result}")
        except (TypeError, ValueError) as error:
            print(f"{type(error).__name__}: {error}")

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        """Add 2 vectors"""
        try:
            result = [float(a + b) for a, b in zip(V1, V2, strict=True)]
            print(f"Add Vector is : {result}")
        except (TypeError, ValueError) as error:
            print(f"{type(error).__name__}: {error}")

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        """Subtract 2 vectors"""
        try:
            result = [float(a - b) for a, b in zip(V1, V2, strict=True)]
            print(f"Sous Vector is: {result}")
        except (TypeError, ValueError) as error:
            print(f"{type(error).__name__}: {error}")
