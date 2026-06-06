from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
import allure
from allure_commons.types import Severity


class TestSauceDemo:

    @allure.feature("Корзина")
    @allure.story("Оформление заказа")
    @allure.title("Проверка итоговой суммы в корзине")
    @allure.description("Авторизация, добавление трёх товаров, переход в корзину, заполнение формы, проверка итоговой суммы")
    @allure.severity(Severity.CRITICAL)
    def test_total_price(self, firefox_driver):
        with allure.step("Открыть сайт магазина"):
            login_page = LoginPage(firefox_driver)
            login_page.open("https://www.saucedemo.com/")

        with allure.step("Авторизация с валидными данными"):
            login_page.login("standard_user", "secret_sauce")

        with allure.step("Добавить товары в корзину"):
            inventory_page = InventoryPage(firefox_driver)
            inventory_page.add_backpack()
            inventory_page.add_bolt_tshirt()
            inventory_page.add_onesie()

        with allure.step("Перейти в корзину и начать оформление"):
            inventory_page.go_to_cart()
            cart_page = CartPage(firefox_driver)
            cart_page.proceed_to_checkout()

        with allure.step("Заполнить информацию о покупателе"):
            checkout_page = CheckoutPage(firefox_driver)
            checkout_page.fill_customer_info("Ivan", "Petrov", "123456")

        with allure.step("Прочитать итоговую сумму и проверить её"):
            total_text = checkout_page.get_total()
            total_value = total_text.split("$")[1]
            assert total_value == "58.29", f"Ожидалось 58.29, получено {total_value}"
