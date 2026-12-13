import logging


logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    a = 10
    b = 0
    result = a / b

except ZeroDivisionError as e:
    logging.error("An error occurred: %s", e)