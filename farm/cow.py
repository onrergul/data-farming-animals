"""This module defines the Cow class."""

from farm.animal import Animal


class Cow(Animal):
    """Represents a cow that inherits from Animal."""


    def __init__(self):
        """Initialize a cow with zero energy and milk."""
        super().__init__()
        self.milk = 0

    def talk(self):
        """Return the sound made by a cow."""
        return "moo"

    def feed(self):
        """Increase energy and produce two liters of milk."""
        super().feed()
        self.milk += 2
