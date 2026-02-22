# yahtzee_refactored.py

from collections import Counter

# Константи (замість магічних чисел)
DICE_COUNT = 5
FACES = 6
YAHTZEE_SCORE = 50
SMALL_STRAIGHT_SCORE = 15
LARGE_STRAIGHT_SCORE = 20


class Yahtzee:

    def __init__(self, *dice):
        if len(dice) != DICE_COUNT:
            raise ValueError("Must provide exactly 5 dice.")
        self.dice = list(dice)
        self.counts = Counter(self.dice)

    # ---------- Базові підрахунки ----------

    def chance(self):
        return sum(self.dice)

    def number_score(self, number):
        """Універсальний метод для ones, twos, threes тощо"""
        return self.dice.count(number) * number

    # ---------- Комбінації ----------

    def yahtzee(self):
        return YAHTZEE_SCORE if 5 in self.counts.values() else 0

    def score_pair(self):
        for value in sorted(self.counts.keys(), reverse=True):
            if self.counts[value] >= 2:
                return value * 2
        return 0

    def two_pair(self):
        pairs = [value for value, count in self.counts.items() if count >= 2]
        if len(pairs) >= 2:
            pairs = sorted(pairs, reverse=True)[:2]
            return sum(pairs) * 2
        return 0

    def three_of_a_kind(self):
        for value, count in self.counts.items():
            if count >= 3:
                return value * 3
        return 0

    def four_of_a_kind(self):
        for value, count in self.counts.items():
            if count >= 4:
                return value * 4
        return 0

    def small_straight(self):
        if set(self.dice) == {1, 2, 3, 4, 5}:
            return SMALL_STRAIGHT_SCORE
        return 0

    def large_straight(self):
        if set(self.dice) == {2, 3, 4, 5, 6}:
            return LARGE_STRAIGHT_SCORE
        return 0

    def full_house(self):
        values = sorted(self.counts.values())
        if values == [2, 3]:
            return sum(self.dice)
        return 0