from pages.calculator_page import CalculatorPage
import allure
from allure_commons.types import Severity


class TestCalculator:

    @allure.feature("Калькулятор")
    @allure.story("Сложение чисел")
    @allure.title("Проверка сложения 7 + 8 с задержкой 45 секунд")
    @allure.description("Тест открывает страницу медленного калькулятора, устанавливает задержку 45 секунд, выполняет сложение 7+8 и проверяет результат")
    @allure.severity(Severity.NORMAL)
    def test_slow_calculation(self, chrome_driver):
        with allure.step("Открыть страницу калькулятора"):
            calc_page = CalculatorPage(chrome_driver)
            url = (
                "https://bonigarcia.dev/selenium-webdriver-java/slow-"
                "calculator.html"
            )
            calc_page.open(url)

        with allure.step("Установить задержку 45 секунд"):
            calc_page.set_delay(45)

        with allure.step("Выполнить вычисление 7 + 8"):
            calc_page.click_seven()
            calc_page.click_plus()
            calc_page.click_eight()
            calc_page.click_equals()

        with allure.step("Получить результат и проверить его"):
            result = calc_page.get_result()
            assert result == "15", f"Ожидалось 15, получено {result}"
