# PriceOye Product Scraper

A Python web scraper built with Playwright that extracts product information from PriceOye and saves the scraped data in a structured JSON format.

## Features

- Scrapes products from PriceOye listing pages
- Supports pagination
- Extracts individual product detail pages
- Extracts product image
- Extracts product name
- Extracts product price
- Extracts discount
- Extracts rating and reviews
- Extracts available colors
- Extracts product specifications
- Extracts product services
- Handles "Show More" specifications
- Uses logging for tracking scraper activity
- Handles errors for individual products without stopping the entire scraper

## Data Extracted

The scraper collects:

- Image URL
- Product name
- Price
- Discount
- Rating
- Reviews
- Colors
- General Features
- Connectivity
- Battery information
- Product services

## Technologies Used

- Python
- Playwright
- JSON
- Logging

## Project Structure

```text
priceoye_scrapere/
│
├── main.py
├── scraper.py
├── config.py
├── logger.py
├── save_json.py
├── data.json
├── requirements.txt
├── .gitignore
└── README.md