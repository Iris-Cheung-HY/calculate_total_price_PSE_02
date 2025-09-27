from main.main import (calculate_total)
import pytest

#@pytest.mark.skip
def test_one_item():
    # Arrange/Act
    cart = ["Cheese"]

    total = calculate_total(cart)

    # Assert
    assert total == 2.5

#@pytest.mark.skip
def test_multiple_item():
    # Arrange/Act
    cart = ["Chicken", "Flour", "Milk"]

    total = calculate_total(cart)

    # Assert
    assert total == 8.75

#@pytest.mark.skip
def test_multiple_item_02():
    # Arrange/Act
    cart = ["Tomato", "Orange", "Beans", "Apple"]

    total = calculate_total(cart)

    # Assert
    assert total == 4.05

#@pytest.mark.skip
def test_empty_list():
    # Arrange/Act
    cart = []

    total = calculate_total(cart)

    # Assert
    assert total == 0.0

#@pytest.mark.skip
def test_duplicate():
    # Arrange/Act
    cart = ["Tomato", "Tomato", "Orange", "Beans", "Apple"]

    total = calculate_total(cart)

    # Assert
    assert total == 4.5

#@pytest.mark.skip
def test_case_sensitive():
    # Arrange/Act
    cart = ["ToMAto", "Tomato", "OrAnge", "Beans", "Apple"]

    total = calculate_total(cart)

    # Assert
    assert total == 4.5

