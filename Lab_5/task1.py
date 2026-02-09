# TODO Написать 3 класса с документацией и аннотацией типов
from typing import List, Union
import doctest
class OatmealChocolateMilk:
    def __init__(self, milk_amount: Union[int, float], oatmeal_amount: Union[int, float],
                 additional_ingredients: List[str] = None):
        """
        Овсянка на шоколадном молоке

        :param milk_amount: количество молока в мл
        :param oatmeal_amount: количество овсянки в граммах
        :param additional_ingredients: список дополнительных ингредиентов

        Примеры:
            >>> oatmeal = OatmealChocolateMilk(200, 50, ['банан', 'мед'])
        """
        if not isinstance(milk_amount, (int, float)):
            raise TypeError("Количество молока число")
        if milk_amount <= 0:
            raise ValueError("Количество молока положительное")

        if not isinstance(oatmeal_amount, (int, float)):
            raise TypeError("Количество овсянки число")
        if oatmeal_amount <= 0:
            raise ValueError("Количество овсянки положительное")

        if additional_ingredients is None:
            additional_ingredients = []
        if not isinstance(additional_ingredients, list):
            raise TypeError("Дополнительные ингредиенты должны быть в виде списка")

        self.milk_amount = milk_amount
        self.oatmeal_amount = oatmeal_amount
        self.additional_ingredients = additional_ingredients

    def ideal_ratio(self) -> float:
        """
        Рассчитываем идеальное соотношение молока к овсянке.

        :return: отношение молока к овсянке (мл/грамм)
        :rtype: float

        Примеры:
            >>> oatmeal = OatmealChocolateMilk(200, 50, ['банан'])
            >>> oatmeal.ideal_ratio()
            4.0
        """
        return self.milk_amount / self.oatmeal_amount

    def add_ingredient(self, ingredient: str) -> None:
        """
        Добавляем новый ингредиент в блюдо.

        :param ingredient: название ингредиента
        :raises TypeError: если ингредиент не является строкой

        Примеры:
            >>> oatmeal = OatmealChocolateMilk(200, 50, [])
            >>> oatmeal.add_ingredient('клубника')
            >>> 'клубника' in oatmeal.additional_ingredients
            True
        """
        if not isinstance(ingredient, str):
            raise TypeError("Ингредиент должен быть строкой")
        self.additional_ingredients.append(ingredient)

    def adjust_portion(self, multiplier: Union[int, float]) -> None:
        """
        Корректирует порцию, увеличивая или уменьшая количество ингредиентов.

        :param multiplier: множитель для изменения порции
        :raises TypeError: если множитель не является числом
        :raises ValueError: если множитель отрицательный

        Примеры:
            >>> oatmeal = OatmealChocolateMilk(200, 50, ['банан'])
            >>> oatmeal.adjust_portion(1.5)
            >>> oatmeal.milk_amount
            300.0
        """
        if not isinstance(multiplier, (int, float)):
            raise TypeError("Множитель это число")
        if multiplier <= 0:
            raise ValueError("Множитель должен быть положительным")

        self.milk_amount *= multiplier
        self.oatmeal_amount *= multiplier


class KnittingFloralGarland:
    def __init__(self, yarn_length: Union[int, float], yarn_needed_per_garland: Union[int, float],
                 knitting_time_per_garland: Union[int, float]):
        """
        Цветочная гирлянда крючком

        :param yarn_length: длина нити в пряже в метрах
        :param yarn_needed_per_garland: количество пряжи, нужное для одной гирлянды в метрах
        :param knitting_time_per_garland: время, затраченное на вязание одной гирлянды в минутах

        Примеры:
            >>> garland = KnittingFloralGarland(100, 5, 30)
        """
        if not isinstance(yarn_length, (int, float)):
            raise TypeError("Длина нити это число")
        if yarn_length <= 0:
            raise ValueError("Длина нити должна быть положительной")

        if not isinstance(yarn_needed_per_garland, (int, float)):
            raise TypeError("Количество пряжи для гирлянды это число")
        if yarn_needed_per_garland <= 0:
            raise ValueError("Количество пряжи для гирлянды должно быть положительным")

        if not isinstance(knitting_time_per_garland, (int, float)):
            raise TypeError("Время вязания это число")
        if knitting_time_per_garland <= 0:
            raise ValueError("Время вязания должно быть положительным")

        self.yarn_length = yarn_length
        self.yarn_needed_per_garland = yarn_needed_per_garland
        self.knitting_time_per_garland = knitting_time_per_garland

    def remaining_yarn(self, completed_garlands: int) -> Union[int, float]:
        """
        Рассчитать оставшуюся пряжу после изготовления указанного количества гирлянд

        :param completed_garlands: количество изготовленных гирлянд
        :return: оставшаяся длина пряжи в метрах
        :rtype: Union[int, float]
        :raises TypeError: если количество гирлянд не является целым числом
        :raises ValueError: если количество гирлянд отрицательное

        Примеры:
            >>> garland = KnittingFloralGarland(100, 5, 30)
            >>> garland.remaining_yarn(10)
            50
        """
        if not isinstance(completed_garlands, int):
            raise TypeError("Количество гирлянд это целое число")
        if completed_garlands < 0:
            raise ValueError("Количество гирлянд не может быть отрицательным")

        used_yarn = completed_garlands * self.yarn_needed_per_garland
        return max(0, self.yarn_length - used_yarn)

    def garlands_from_one_skein(self) -> int:
        """
        Рассчитываем максимальное количество гирлянд, которое можно сделать из всей пряжи

        :return: количество гирлянд
        :rtype: int

        Примеры:
            >>> garland = KnittingFloralGarland(100, 5, 30)
            >>> garland.garlands_from_one_skein()
            20
        """
        return int(self.yarn_length // self.yarn_needed_per_garland)

    def total_knitting_time(self) -> Union[int, float]:
        """
        Рассчитываем общее время, необходимое для вязания всех возможных гирлянд из мотка

        :return: общее время в минутах
        :rtype: Union[int, float]

        Примеры:
            >>> garland = KnittingFloralGarland(100, 5, 30)
            >>> garland.total_knitting_time()
            600
        """
        total_garlands = self.garlands_from_one_skein()
        return total_garlands * self.knitting_time_per_garland


class GinTonic:
    def __init__(self, gin_amount: Union[int, float], tonic_amount: Union[int, float],
                 additional_ingredients: List[str] = None):
        """
        Коктейль Джин Тоник

        :param gin_amount: количество джина в мл
        :param tonic_amount: количество тоника в мл
        :param additional_ingredients: список дополнительных ингредиентов

        Примеры:
            >>> cocktail = GinTonic(40, 160, ['лимон', 'мята'])
        """
        if not isinstance(gin_amount, (int, float)):
            raise TypeError("Количество джина это число")
        if gin_amount <= 0:
            raise ValueError("Количество джина это положительные число")

        if not isinstance(tonic_amount, (int, float)):
            raise TypeError("Количество тоника это число")
        if tonic_amount <= 0:
            raise ValueError("Количество тоника это положительные число")

        if additional_ingredients is None:
            additional_ingredients = []
        if not isinstance(additional_ingredients, list):
            raise TypeError("Дополнительные ингредиенты должны быть представлены в виде списка")

        self.gin_amount = gin_amount
        self.tonic_amount = tonic_amount
        self.additional_ingredients = additional_ingredients

    def ratio_gin_to_tonic(self) -> float:
        """
        Рассчитывает соотношение джина к тонику

        :return: отношение джина к тонику
        :rtype: float

        Примеры:
            >>> cocktail = GinTonic(40, 160, ['лимон'])
            >>> cocktail.ratio_gin_to_tonic()
            0.25
        """
        return self.gin_amount / self.tonic_amount

    def strengthen_cocktail(self, additional_gin: Union[int, float]) -> None:
        """
        Делает коктель алкогольнее, добавляя больше джина

        :param additional_gin: дополнительное количество джина в мл
        :raises TypeError: если добавляемое количество не является числом
        :raises ValueError: если добавляемое количество отрицательное

        Примеры:
            >>> cocktail = GinTonic(40, 160, ['лимон'])
            >>> cocktail.strengthen_cocktail(10)
            >>> cocktail.gin_amount
            50
        """
        if not isinstance(additional_gin, (int, float)):
            raise TypeError("Добавляемое количество джина должно быть числом")
        if additional_gin < 0:
            raise ValueError("Добавляемое количество джина не может быть отрицательным")

        self.gin_amount += additional_gin

    def add_garnish(self, garnish: str) -> None:
        """
        Добавляет закуску к коктейлю

        :param garnish: название закуски
        :raises TypeError: если закуска не является строкой

        Примеры:
            >>> cocktail = GinTonic(40, 160, ['лимон'])
            >>> cocktail.add_garnish('оливка')
            >>> 'оливка' in cocktail.additional_ingredients
            True
        """
        if not isinstance(garnish, str):
            raise TypeError("Закуска должна быть строкой")
        self.additional_ingredients.append(garnish)


if __name__ == "__main__":
    # Проверка работоспособности экземпляров класса с помощью doctest
    doctest.testmod()

    # Примеры использования классов
    print("=== Примеры использования ===")

    # Овсянка на шоколадном молоке
    print("\n--- Овсянка на шоколадном молоке ---")
    oatmeal = OatmealChocolateMilk(250, 60, ['банан', 'мед'])
    print(f"Соотношение молока к овсянке: {oatmeal.ideal_ratio()}")
    oatmeal.add_ingredient('вишня')
    print(f"Ингредиенты: {oatmeal.additional_ingredients}")

    # Вязание гирлянды
    print("\n--- Вязание цветочной гирлянды ---")
    garland = KnittingFloralGarland(120, 6, 25)
    print(f"Количество гирлянд из мотка: {garland.garlands_from_one_skein()}")
    print(f"Общее время вязания: {garland.total_knitting_time()} минут")
    print(f"Остаток пряжи после 10 гирлянд: {garland.remaining_yarn(10)} м")

    # Джин тоник
    print("\n--- Джин тоник ---")
    cocktail = GinTonic(50, 150, ['лимон'])
    print(f"Соотношение джина к тонику: {cocktail.ratio_gin_to_tonic()}")
    cocktail.strengthen_cocktail(15)
    print(f"Укрепленный коктейль, джин: {cocktail.gin_amount} мл")
    cocktail.add_garnish('мята')
    print(f"Закуска: {cocktail.additional_ingredients}")