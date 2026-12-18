"""This module defines the Chicken class."""

from farm.animal import Animal


class Chicken(Animal):
    """Represents a chicken that inherits from Animal."""


    def __init__(self, gender):
        """Initialize a chicken with its gender and zero energy."""
        super().__init__()
        self.gender = gender

    def talk(self):
        """Return the chicken's sound based on its gender."""
        if self.gender == "female":
            return "cluck cluck"
        return "cock-a-doodle-doo"
