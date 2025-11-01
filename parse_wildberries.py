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
            EC.presence_of_element_located((By.CSS_SELECTOR, 'article.product-card'))
        )
        html = driver.page_source
        soup = BeautifulSoup(html, 'html.parser')
        
        goods = soup.find_all('article', class_='product-card j-card-item j-analitics-item')
        for ga in goods:
            g1 = ga.find('div', class_='product-card__middle-wrap')
            if g1:
                # Получаем цену
                price_tag = g1.find('ins', class_='price__lower-price wallet-price')
                price_text = price_tag.text if price_tag else "Нет цены"
                # Получаем бренд
                brand_tag = g1.find('h2', class_='product-card__brand-wrap')
                brand_text = brand_tag.text if brand_tag else "Нет бренда"
                # Получаем рейтинг
                rate_tag = g1.find('h2', class_='product-card__rating-wrap rating--XgAbI override--GIYhO')
                rate_text = rate_tag.text if brand_tag else "Нет рейтинга"
                # Записываем в Excel
                ws.append([brand_text.strip(), price_text.strip(), rate_text.strip()])
                #найдем следующую страницу
                goods1 = soup.find('div', class_='pagination')
                pag_tag1=goods1.find_all('a', class_='pagination-item pagination__item j-page')
                t=pag_tag1[0].get('href') 
                print(t)
                
    except Exception as e:
        print(f"Ошибка: {e}")
    break
driver.quit()
# Сохраняем файл
wb.save("wildberries_products.xlsx")

# пагинацию сделать class= pagination