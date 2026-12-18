"""
Simulate a farming diary with cows and chickens.

Demonstrate animal sounds, feeding behavior,
energy gain and resource production.
"""

from farm.cow import Cow
from farm.chicken import Chicken

print("\n\n📝 Üçüncü Gün: Hayvanlar Konuşuyor")

# 1. Kodu okuyun ve sınıfları kodlamak için bazı ipuçları toplayın.
cow = Cow()
female_chicken = Chicken('female')
male_chicken = Chicken('male')

print(f"İnek {cow.talk()} diyor.")
print(f"Dişi tavuk {female_chicken.talk()} diyor.")
print(f"Erkek tavuk {male_chicken.talk()} diyor")

print("\n\n📝 Dördüncü Gün: Hayvanları Besle")

# 1. Store all animals in a list
animals = [cow, female_chicken, male_chicken]

# 2. Feed each animal
for animal in animals:
    animal.feed()

# 3. Display production results
print(f"The cow produced {cow.milk} liters of milk")
print(f"The female chicken produced {female_chicken.eggs} eggs")
print(f"The male chicken produced {male_chicken.eggs} eggs")

# 4. Aşağıdaki 3 satırı yazdırın:
# "The cow produced ## liters of milk"
# "The female chicken produced ## eggs"
# "The male chicken produced ## eggs"
