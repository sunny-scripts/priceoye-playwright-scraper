import json
from logger import logger


def save_json(products_list):

    with open("products_json.json", "w", encoding="utf-8") as file:

        json.dump(
            products_list,
            file,
            indent=4,
            ensure_ascii=False
        )

    logger.info("JSON file successfully created!")