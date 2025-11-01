from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import openpyxl

# Создаём рабочую книгу и лист
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Товары"

# Заголовки столбцов
ws.append(["Бренд", "Цена", "Рейтинг"])

driver = webdriver.Chrome()
driver.get("https://www.wildberries.ru/catalog/0/search.aspx?search=%D0%BA%D1%83%D1%80%D1%82%D0%BA%D0%B0%20%D0%B7%D0%B8%D0%BC%D0%BD%D1%8F%D1%8F%20%D0%B6%D0%B5%D0%BD%D1%81%D0%BA%D0%B0%D1%8F")

while True:
    try:
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '.pagination'))
        )
        html = driver.page_source
        soup = BeautifulSoup(html, 'html.parser')
        
        goods = soup.find('div', class_='pagination')
        pag_tag1=goods.find_all('a', class_='pagination-item pagination__item j-page')
        
        for tag in pag_tag1 :
            t=tag.get('href') 
                
    except Exception as e:
        print(f"Ошибка: {e}")
    break
driver.quit()
# Сохраняем файл
# wb.save("wildberries_products.xlsx")

# пагинацию сделать class= pagination