from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Class representing KING!"""
    def __init__(self, first_name: str, is_alive: bool = True):
        """CREATE THE FALSE KING!"""
        super().__init__(first_name, is_alive)

    def set_eyes(self, eyes: str):
        """Modify the eye color"""
        self.__dict__["eyes"] = eyes

    def set_hairs(self, hairs: str):
        """Modify the hair color"""
        self.__dict__["hairs"] = hairs

    def get_eyes(self) -> str:
        """Get the eye color"""
        return self.__dict__["eyes"]

    def get_hairs(self) -> str:
        """Get the hair color"""
        return self.__dict__["hairs"]

    eyes = property(get_eyes, set_eyes)
    hairs = property(get_hairs, set_hairs)
