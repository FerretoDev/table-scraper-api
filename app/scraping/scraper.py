import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


def scrape_data(url: str):
    """Scrapes data from a specified webpage using Selenium.

    This function navigates to a given URL and extracts data from a table present on the webpage. The extracted data is returned as a list of rows, where each row contains the values of the table cells.

    Args:
        url (str): The URL of the webpage to scrape data from.

    Returns:
        list: A list of rows containing the scraped data, where each row is a list of cell values.

    Raises:
        WebDriverException: If there is an issue with the Selenium WebDriver.
    """

    # Configurar Selenium
    options = Options()
    options.add_argument("--headless=new")  # sin ventana, para servidores y contenedores
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    if chrome_bin := os.getenv("CHROME_BIN"):
        options.binary_location = chrome_bin
    service = Service(os.getenv("CHROMEDRIVER_PATH")) if os.getenv("CHROMEDRIVER_PATH") else None
    driver = webdriver.Chrome(options=options, service=service)

    try:
        driver.get(url)
        elements = driver.find_elements(By.CSS_SELECTOR, "table tr")
        data = []
        for element in elements:
            if row := [cell.text for cell in element.find_elements(By.TAG_NAME, "td")]:
                data.append(row)
    finally:
        driver.quit()  # cierra el navegador aunque falle la carga

    return data
