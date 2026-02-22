# test_yahtzee_refactored.py

import pytest
from yahtzee import Yahtzee


def test_chance():
    game = Yahtzee(2, 3, 4, 5, 1)
    assert game.chance() == 15


def test_ones():
    game = Yahtzee(1, 2, 1, 4, 1)
    assert game.number_score(1) == 3


def test_pair():
    game = Yahtzee(3, 4, 3, 5, 6)
    assert game.score_pair() == 6


def test_two_pair():
    game = Yahtzee(3, 3, 5, 5, 1)
    assert game.two_pair() == 16


def test_three_of_a_kind():
    game = Yahtzee(5, 5, 5, 2, 3)
    assert game.three_of_a_kind() == 15


def test_four_of_a_kind():
    game = Yahtzee(2, 2, 2, 2, 5)
    assert game.four_of_a_kind() == 8


def test_small_straight():
    game = Yahtzee(1, 2, 3, 4, 5)
    assert game.small_straight() == 15


def test_large_straight():
    game = Yahtzee(2, 3, 4, 5, 6)
    assert game.large_straight() == 20


def test_full_house():
    game = Yahtzee(2, 2, 3, 3, 3)
    assert game.full_house() == 13


def test_yahtzee():
    game = Yahtzee(6, 6, 6, 6, 6)
    assert game.yahtzee() == 50