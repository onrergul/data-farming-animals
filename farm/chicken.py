"""This module defines the Chicken class."""

from farm.animal import Animal


class Chicken(Animal):
    """Represents a chicken that inherits from Animal."""


    def __init__(self, gender):
        """Initialize a chicken with its gender and zero energy."""
        super().__init__()
        self.gender = gender
        self.eggs = 0

    def talk(self):
        """Return the chicken's sound based on its gender."""
        if self.gender == "female":
            return "cluck cluck"
        return "cock-a-doodle-doo"

    def feed(self):
        """Increase energy and produce two eggs if female."""
        super().feed()
        if self.gender == "female":
            self.eggs += 2
