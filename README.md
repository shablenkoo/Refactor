# Yahtzee Game Refactoring

The project implements scoring logic for the classic dice game Yahtzee.

The project contains:

1. yahtzee.py – main class that implements scoring logic.
2. test_yahtzee.py – unit tests implemented using pytest.

Class used in tests:
Yahtzee

---

Static analysis results (pylint):

1. Code duplication
Problems: Repeated logic in methods ones, twos, threes, fours, fives, sixes.
Repeated creation of counts arrays in multiple methods (score_pair, two_pair, three_of_a_kind, four_of_a_kind, fullHouse, etc.).

Damaging impact:
- Harder to maintain the code.
- Any logic change must be duplicated in multiple places.
- Increased risk of inconsistency and bugs.

---

2. Magic numbers

Problems:
Hardcoded values:
- 5 – number of dice
- 6 – number of faces
- 50 – Yahtzee score
- 15 – Small Straight score
- 20 – Large Straight score

Damaging impact:
- Reduced readability.
- Difficult to modify game rules.
- No clear semantic meaning of constants.

---

3. Excessive complexity of functions

Problems:
Some methods (e.g. fullHouse, score_pair, two_pair) contain multiple loops and conditional branches.

Damaging impact:
- Difficult to read and understand.
- Harder to test edge cases.
- Higher probability of logical errors during modification.

---

4. Mixed static and instance methods

Problems:
Class Yahtzee contains both:
- Static methods (chance, ones, twos, etc.)
- Instance methods (fours, fives, sixes)

Damaging impact:
- Inconsistent design.
- Violates Single Responsibility Principle.
- Makes class harder to extend.

---

5. Overriding built-in names

Problems:
Variable name "sum" is used in several methods.

Damaging impact:
- Overrides Python built-in function sum().
- Can cause unexpected behavior.
- Reduces code clarity.

---

6. Missing docstrings

Problems:
The class and most methods do not contain documentation strings.

Damaging impact:
- Hard to understand purpose of methods.
- Complicates teamwork.
- Reduces code maintainability.

---

Unit tests (pytest)

Tests check key scoring scenarios:
- Chance (sum of all dice)
- Yahtzee (five equal dice)
- Number scoring (ones, twos, threes, etc.)
- Pair and Two Pair
- Three of a kind
- Four of a kind
- Small Straight
- Large Straight
- Full House

Running tests:

# pytest -v

Expected result:

test_yahtzee.py::test_chance PASSED
test_yahtzee.py::test_yahtzee PASSED
...
================== XX passed ==================

---

Conclusions & Recommendations

The code works correctly and passes unit tests, but contains several code smells:
- duplicated logic
- magic numbers
- complex conditional structures
- inconsistent class design
- missing documentation

Recommendations:

- Replace duplicated logic with reusable helper methods.
- Introduce named constants instead of magic numbers.
- Refactor complex methods into smaller functions.
- Use consistent object-oriented design (either static or instance methods).
- Add docstrings to all classes and methods.
- Expand unit test coverage to include additional edge cases.