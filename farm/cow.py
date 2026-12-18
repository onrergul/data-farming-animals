"""This module defines the Cow class."""

from farm.animal import Animal


class Cow(Animal):
    """Represents a cow that inherits from Animal."""


    def talk(self):
        """Return the sound made by a cow."""
        return "moo"
