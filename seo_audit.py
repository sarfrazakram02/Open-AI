from selenium import webdriver
from bs4 import BeautifulSoup
import requests

def audit_seo(url):
    driver = webdriver.Chrome()
    driver.get(url)
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    driver.quit()
    title = soup.title.string if soup.title else None
    meta_desc = soup.find('meta', attrs={'name': 'description'})
    meta_desc = meta_desc['content'] if meta_desc else None
    h1 = soup.find('h1').text if soup.find('h1') else None
    return {
        'title': title,
        'meta_description': meta_desc,
        'h1': h1
    }
