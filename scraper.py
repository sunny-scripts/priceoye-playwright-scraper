from playwright.sync_api import sync_playwright
from config import Base_Url,time_out,Total_pages
from urllib.parse import urljoin
from logger import logger


def priceoye():
 
 with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto(Base_Url,timeout=time_out)

    products_list = []

    for page_num in range(1,Total_pages + 1):

        listining_url = page.url

        products = page.locator('#product_list_scroll_identifier > div a')

        products_urls = []

        for product in products.all():
            product_Url = product.get_attribute("href")
            
            if product_Url:

               products_urls.append(product_Url)

        for detail_page_url in products_urls:

            try:

              logger.info(f"Detail Page_Url : {detail_page_url}  ")

              page.goto(detail_page_url,timeout=time_out)

              logger.info(f"Detail Page Title : {page.title()}  ")
         
              # IMAGE

              img = page.locator('img[alt="slider-image"]').first.get_attribute('src')
              image_link = urljoin(Base_Url,img)

              # product name and 

              product_name = page.locator('.product-title-text').inner_text().strip()

              # product price
            
              product_price = page.locator('#product-summary > div:nth-child(4) > div > div > div.product-prcing-sections > div.product-prcing-section > span > span').first.text_content().strip()
              product_original_price = page.locator("#product-summary > div:nth-child(4) > div > div > div.product-prcing-sections > div.product-prcing-section > div.save-retail-pricebox > div > span").inner_text().strip()

               # total discount 

              discount = page.locator('.save-price')
              if discount.count() > 0:
                   product_discount = discount.first.text_content().strip()
              else:
                    product_discount = "N/A"

              # rating

              rating = page.locator('.rating-pionts')
              if rating.count() > 0:
                    product_rating = rating.first.text_content().strip()
              else:
                    product_rating = "N/A"

            # reviews 
                          
              reviews = page.locator('.rating-count')
              if reviews.count() > 0:
                   product_reviews = reviews.first.text_content().strip()
              else:
                   product_reviews = "N/A"

               # colours

              colour = page.locator(".color-name")

              colours = {}
              
              for i in range(colour.count()):
                    product_colour = colour.nth(i).inner_text()
                    colours[f"colour {i + 1}"] = product_colour

              cards1 = page.locator(".services-spec")
              
              services = {}  
              for  i in range(cards1.count()):
                    terms1 = cards1.nth(i).locator("strong")
                    details1 = cards1.nth(i).locator("span")
              
                    for j in range(terms1.count()):
                        keys = terms1.nth(j).inner_text().strip()
                        values = details1.nth(j).inner_text().strip()
              
                        services[keys] = values
                    

              
              #specification

              page.mouse.wheel(0,6000)
              page.wait_for_timeout(1000)

              show_more = page.locator("#product-specs").get_by_role(
                  "button",
                  name="Show More"
                 )

              if show_more.count() > 0:
                     show_more.click()
                     #page.wait_for_timeout(1000)

              cards = page.locator(".p-spec-table")

              specifications = {}

              for i in range(cards.count()):

                   title = cards.nth(i).locator("h6").inner_text().strip()

                   terms = cards.nth(i).locator("dt")
                   details = cards.nth(i).locator("dd")

                   section_data = {}

                   for j in range(terms.count()):

                       key = terms.nth(j).inner_text().strip()
                       value = details.nth(j).inner_text().strip()

                       section_data[key] = value

                   specifications[title] = section_data
  

               # Dicytionary

              product_dictionary = {
                "image_link" : image_link,
                "name" : product_name,
                "market_price" : product_original_price,
                "discount" : product_discount,
                "price" : product_price,
                "rating" : product_rating,
                "reviews" : product_reviews,
                "colours" : colours,
                "specifications" : specifications,
                "services" : services
              }

              products_list.append(product_dictionary)
            except Exception as e:
                logger.error(f"failed:{detail_page_url} | {e}")
                continue

        page.goto(listining_url)
        logger.info(f"page { page_num } successfull scraped" )
        if page_num <  5:
           button = page.get_by_text("Next")
           button.click()
           page.wait_for_load_state("networkidle")
    browser.close()
    return products_list
