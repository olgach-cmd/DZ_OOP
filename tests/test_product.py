import pytest


def test_product_init(product):
    assert product.name == "Samsung Galaxy S23 Ultra"
    assert product.description == "256GB, Серый цвет, 200MP камера"
    assert product.price == 180000.0
    assert product.quantity == 5


def test_product_dict(product_dict):
    assert product_dict.name == "Iphone 15"
    assert product_dict.description == "512GB, Gray space"
    assert product_dict.price == 210000.0
    assert product_dict.quantity == 8


def test_product_setter(capsys, product):
    product.price = 800
    assert product.price == 800
    product.price = -100
    message = capsys.readouterr()
    assert message.out.strip().split("\n")[-1] == "Цена не должна быть нулевая или отрицательная"
    assert product.price == 800
    product.price = 0
    message = capsys.readouterr()
    assert message.out.strip().split("\n")[-1] == "Цена не должна быть нулевая или отрицательная"
    assert product.price == 800
    product.price = 500
    assert product.price == 500


def test_product_add(product, product1, product2):
    assert product + product1 == 2580000.0
    assert product + product2 == 1334000.0


def test_smartphone_init(smartphone1):
    assert smartphone1.name == "Samsung Galaxy S23 Ultra"
    assert smartphone1.description == "256GB, Серый цвет, 200MP камера"
    assert smartphone1.price == 180000.0
    assert smartphone1.quantity == 5
    assert smartphone1.efficiency == 95.5
    assert smartphone1.model == "S23 Ultra"
    assert smartphone1.memory == 256
    assert smartphone1.color == "Серый"


def test_lawngrass_init(lawngrass):
    assert lawngrass.name == "Газонная трава"
    assert lawngrass.description == "Элитная трава для газона"
    assert lawngrass.price == 500.0
    assert lawngrass.quantity == 20
    assert lawngrass.country == "Россия"
    assert lawngrass.germination_period == "7 дней"
    assert lawngrass.color == "Зеленый"


def test_heirs_product_add_ok(smartphone1, smartphone2):
    assert smartphone1 + smartphone2 == 2580000.0


def test_heirs_product_add_err(smartphone1, lawngrass):
    with pytest.raises(TypeError):
        smartphone1 + lawngrass
