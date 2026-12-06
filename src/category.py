from src.lawngrass_product import LawnGrass
from src.product import Product
from src.smartphone_product import Smartphone


class Category:
    name: str
    description: str
    products: list

    category_count = 0
    product_count = 0

    def __init__(self, name, description, products):
        self.name = name
        self.description = description
        self.__products = products if products else []

        Category.category_count += 1
        Category.product_count += len(products)

    def __str__(self):
        quantity_products = 0
        for product in self.__products:
            quantity_products += product.quantity
        return f"{self.name}, количество продуктов: {quantity_products} шт."

    def add_product(self, product):
        """Добавляет новый продукт в список"""
        if isinstance(product, Product):
            self.__products.append(product)
            Category.product_count += 1
        else:
            raise TypeError

    @property
    def products(self):
        """Возвращает список продуктов"""
        list_products = ""
        for product in self.__products:
            list_products += f"{str(product)}\n"
        return list_products
