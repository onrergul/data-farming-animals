"""Unit tests for the Cow class."""

import unittest

from farm.animal import Animal
from farm.cow import Cow


class TestCow(unittest.TestCase):
    """Test the behavior of the Cow class."""

    def setUp(self):
        """Create a new cow before each test."""
        self.cow = Cow()

    def test_initialize_sets_milk_to_zero(self):
        """Test that milk is initialized to zero."""
        self.assertEqual(self.cow.milk, 0)

    def test_initialize_sets_energy_to_zero(self):
        """Test that energy is initialized to zero."""
        self.assertEqual(self.cow.energy, 0)

    def test_feed_extends_method(self):
        """Test that Cow defines its own feed method."""
        self.assertIsNot(Cow.feed, Animal.feed)

    def test_feed_adds_milk(self):
        """Test that each feeding produces two liters of milk."""
        self.cow.feed()
        self.assertEqual(self.cow.milk, 2)

        self.cow.feed()
        self.assertEqual(self.cow.milk, 4)

    def test_feed_adds_energy(self):
        """Test that each feeding increases energy by one."""
        self.cow.feed()
        self.assertEqual(self.cow.energy, 1)

        self.cow.feed()
        self.assertEqual(self.cow.energy, 2)

    def test_talk_returns_moo(self):
        """Test that the cow returns the correct sound."""
        self.assertEqual(self.cow.talk(), "moo")
