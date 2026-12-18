# pylint: disable=too-few-public-methods

"""This module defines the base class for farm animals."""


class Animal:
    """Represents an animal with an energy level."""


    def __init__(self):
        """Initialize an animal with zero energy."""
        self.energy = 0

    def feed(self):
        """Increase the animal's energy by one."""
        self.energy += 1
