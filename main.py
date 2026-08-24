from scraper import priceoye
from save_json import save_json


data = priceoye()
save_json(data)
