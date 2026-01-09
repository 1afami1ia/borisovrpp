import logging
import timeit

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
log_handler = logging.FileHandler(f"logs/{__name__}.log", mode='w', encoding='utf-8')
log_formatter = logging.Formatter(
    "%(name)s %(asctime)s %(levelname)s %(message)s",
    datefmt='%Y-%m-%d %H:%M:%S'
)
log_handler.setFormatter(log_formatter)
logger.addHandler(log_handler)

console_output = logging.StreamHandler()
console_output.setFormatter(log_formatter)
logger.addHandler(console_output)

logger.info(f"Начинается тестирование модуля {__name__}...")


def sorting_test(input_data, expected_output):
    """
    Проверяет, совпадает ли результат сортировки с ожидаемым.
    :param input_data: входные данные для сортировки
    :param expected_output: ожидаемый результат
    :return: True если результат соответствует ожидаемому, иначе False
    """
    try:
        sorted_result = sorted(input_data)
        if sorted_result == expected_output:
            logger.info(f"Успешная сортировка: {input_data} -> {sorted_result}")
            return True
        else:
            logger.warning(f"Сортировка дала неожиданный результат: {input_data} -> {sorted_result} (ожидалось: {expected_output})")
            return False
    except Exception as error:
        logger.error(f"Произошла ошибка при сортировке {input_data}: {error}")
        return False


def timing_test(function_to_test, test_data):
    execution_time = timeit.timeit(lambda: function_to_test(test_data), globals=globals(), number=1)
    logger.info(f"Время выполнения функции {function_to_test.__name__}: {execution_time:.6f} секунд")
    return execution_time