import pytest
from unittest.mock import Mock


class TestBurger:

    def test_new_burger_has_no_bun(self, burger):
        assert burger.bun is None


    def test_new_burger_has_no_ingredients(self, burger):
        assert burger.ingredients == []


    def test_set_buns_saves_bun(self, burger):
        bun = Mock()

        burger.set_buns(bun)

        assert burger.bun == bun


    def test_add_ingredient_adds_it_to_list(self, burger):
        ingredient = Mock()
        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]


    def test_remove_ingredient_from_ingredients(self, burger):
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
        (100, [], 200),          # только булка
        (100, [50], 250),        # один ингредиент
        (100, [200, 200], 600),  # несколько ингредиентов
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


    def test_get_receipt(self, burger):
        bun = Mock()
        ingredient = Mock()

        bun.get_name.return_value = "булка"
        bun.get_price.return_value = 100

        ingredient.get_type.return_value = "SAUCE"
        ingredient.get_name.return_value = "помидор"
        ingredient.get_price.return_value = 150

        burger.set_buns(bun)
        burger.add_ingredient(ingredient)
        actual_result = burger.get_receipt()

        expected_receipt = (
            "(==== булка ====)\n"
            "= sauce помидор =\n"
            "(==== булка ====)\n"
            "\n"
            "Price: 350"
        )

        assert actual_result == expected_receipt
