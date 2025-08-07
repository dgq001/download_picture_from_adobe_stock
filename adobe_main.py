import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Create a folder to save images
category = 'water bottle'
image_folder = f'./adobe_{category}'
os.makedirs(image_folder, exist_ok=True)

def download_images_from_adobe_stock(base_url, start_page=1, end_page=15, num_images_per_page=150):
    """Download images from Adobe Stock."""
    # 使用 Chrome 浏览器
    options = webdriver.ChromeOptions()
    options.headless = True  # 隐藏浏览器界面

    # 初始化 WebDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    # driver = webdriver.Chrome()  # Ensure chromedriver is in your PATH
    downloaded_count = 0

    for page in range(start_page, end_page + 1):
        url = f"{base_url}&search_page={page}"
        driver.get(url)
        print(f"Fetching images from page {page}...")

        # Scroll down the page to load more images
        scroll_pause_time = 2
        scroll_increment = 500      # 每次滚动的距离（像素）
        last_height = driver.execute_script("return document.body.scrollHeight")

        while True:
            # 获取当前页面高度
            current_height = driver.execute_script("return window.pageYOffset + window.innerHeight")

            # 滚动页面
            driver.execute_script(f"window.scrollBy(0, {scroll_increment});")

            # 等待页面加载
            time.sleep(scroll_pause_time)

            # 计算新的滚动高度
            new_height = driver.execute_script("return document.body.scrollHeight")
            if current_height >= new_height:
                break
            last_height = new_height

        # Get image elements
        # img_elements = driver.find_elements(By.CSS_SELECTOR, "img._2UpQX")
        img_elements = driver.find_elements(By.TAG_NAME, "img")

        # Download images
        for img in img_elements:
            if downloaded_count >= num_images_per_page * end_page:
                break
            try:
                img_url = img.get_attribute('src')
                if img_url is not None and "http" in img_url:

                    # 使用 Chrome 浏览器
                    options = webdriver.ChromeOptions()
                    options.headless = True  # 隐藏浏览器界面

                    # 初始化 WebDriver
                    service = Service(ChromeDriverManager().install())
                    driver_1 = webdriver.Chrome(service=service, options=options)

                    # 打开图片链接
                    driver_1.get(img_url)

                    # 保存图片
                    with open(f"{image_folder}/{category}_{downloaded_count}.{img_url.split('.')[-1]}", 'wb') as file:
                        img_elements_1 = driver_1.find_elements(By.TAG_NAME, "img")
                        if img_elements_1:
                            img_element_1 = img_elements_1[0]
                            file.write(img_element_1.screenshot_as_png)
                            print(f'图片下载成功！{downloaded_count}')

                    # 关闭浏览器
                    driver_1.quit()
                    downloaded_count += 1

            except Exception as e:
                print(f"Could not download image {downloaded_count}: {e}")

    # Close the browser
    driver.quit()

# Base URL of the Adobe Stock search page with limit set to 100 per page
base_adobe_stock_url = 'https://stock.adobe.com/search?filters%5Bcontent_type%3Aphoto%5D=1&filters%5Bcontent_type%3Aillustration%5D=1&filters%5Bcontent_type%3Azip_vector%5D=1&filters%5Bcontent_type%3Avideo%5D=1&filters%5Bcontent_type%3Atemplate%5D=1&filters%5Bcontent_type%3A3d%5D=1&filters%5Bcontent_type%3Aimage%5D=1&filters%5Bcontent_type%3Aaudio%5D=0&filters%5Binclude_stock_enterprise%5D=0&filters%5Bis_editorial%5D=0&k=drink+bottle+isolated&order=relevance&limit=100&search_page=1&search_type=usertyped&acp=&aco=drink+bottle+isolated&get_facets=0&asset_id=548735693'
# Download images from Adobe Stock, iterating over 15 pages
download_images_from_adobe_stock(base_adobe_stock_url, start_page=1, end_page=100)
