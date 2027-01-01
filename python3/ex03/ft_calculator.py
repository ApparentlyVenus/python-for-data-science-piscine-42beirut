class calculator:
    """The calculator class representation"""
    def __init__(self, vector: list):
        """Store the vector to calculate with"""
        self.vector = vector

    def __add__(self, object) -> None:
        """Add to vector"""
        self.vector = [value + object for value in self.vector]
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiply the vector"""
        self.vector = [value * object for value in self.vector]
        print(self.vector)

    def __sub__(self, object) -> None:
        """Substract from vector"""
        self.vector = [value - object for value in self.vector]
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divide the vector"""
        if object == 0:
            print("Error: division by zero")
            return
        self.vector = [value / object for value in self.vector]
        print(self.vector)
