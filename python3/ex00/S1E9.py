from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract character class"""
    @abstractmethod
    def __init__(self, first_name: str, is_alive: bool = True):
        """Create character with first name and alive status"""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """Set alive status to false"""
        self.is_alive = False


class Stark(Character):
    """Class representing a Stark character"""
    def __init__(self, first_name: str, is_alive: bool = True):
        """Create a Stark character with first name and alive status"""
        super().__init__(first_name, is_alive)
