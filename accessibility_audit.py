from selenium import webdriver
from bs4 import BeautifulSoup

def audit_accessibility(url):
    driver = webdriver.Chrome()
    driver.get(url)
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    driver.quit()
    images = soup.find_all('img')
    missing_alt = [img.get('src') for img in images if not img.get('alt') and img.get('src')]
    return {
        'missing_alt_images': missing_alt,
        'total_images': len(images)
    }
