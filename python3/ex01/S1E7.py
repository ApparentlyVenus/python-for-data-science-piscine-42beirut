from S1E9 import Character


class Baratheon(Character):
    """Class representing a Baratheon character"""
    def __init__(self, first_name: str, is_alive: bool = True):
        """Create a Baratheon character"""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def __str__(self) -> str:
        """Return the family traits as a string"""
        traits = {self.family_name, self.eyes, self.hairs}
        return f"Vector: {traits}"

    def __repr__(self) -> str:
        """Return the same as __str__"""
        return self.__str__()


class Lannister(Character):
    """Class representing a Lannister character"""
    def __init__(self, first_name: str, is_alive: bool = True):
        """Create a Lannister character"""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def __str__(self) -> str:
        """Return the family traits as a string"""
        traits = {self.family_name, self.eyes, self.hairs}
        return f"Vector: {traits}"

    def __repr__(self) -> str:
        """Return the same as __str__"""
        return self.__str__()

    @classmethod
    def create_lannister(cls, first_name: str, is_alive: bool = True):
        """Create and return a new Lannister."""
        return cls(first_name, is_alive)
