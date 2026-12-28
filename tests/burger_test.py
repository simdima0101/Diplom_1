import pytest
from unittest.mock import Mock

from praktikum.bun import Bun
from praktikum.burger import Burger


class TestBurger:

    def test_create_burger(self, burger):
        assert burger.bun == None
        assert burger.ingredients == []


    def test_set_buns_saves_bun(self, burger):
        bun = Mock()

        burger.set_buns(bun)

        assert burger.bun == bun


    def test_add_ingredient_adds_it_to_list(self, burger):
        ingredient = Mock()
        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]


    def test_remove_ingridient_from_ingridients(self, burger):
        first = Mock()
        second = Mock()
        burger.add_ingredient(first)
        burger.add_ingredient(second)

        burger.remove_ingredient(0)

        assert burger.ingredients == [second]


    def test_move_ingredient(self, burger):
        first = Mock()
        second = Mock()
        burger.add_ingredient(first)
        burger.add_ingredient(second)

        burger.move_ingredient(0, 1)

        assert burger.ingredients == [second, first]


    @pytest.mark.parametrize(
    "bun_price, ingredient_prices, expected_price",
    [
        (100, [150], 200),          # только булка
        (100, [50], 100),        # один ингредиент
        (335, [200, 200], 115),  # несколько ингредиентов
    ],
)
    def test_get_price(self, burger, bun_price, ingredient_prices, expected_price):
        bun = Mock()
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)

        for price in ingredient_prices:
            ingredient = Mock()
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_price
