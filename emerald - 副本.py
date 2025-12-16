import time
import random
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager

# 配置参数
BASE_URL = "https://www.thenaturalsapphirecompany.com/blue-sapphires/?page="
TOTAL_PAGES = 121
VIEWPORT_SIZE = {'width': 1440, 'height': 900}

def setup_browser():
    """正确配置浏览器实例"""
    chrome_options = Options()
    chrome_options.add_argument(f"--window-size={VIEWPORT_SIZE['width']},{VIEWPORT_SIZE['height']}")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    
    # 关键修复：使用Service对象
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver

def simulate_real_visit(driver, page_num):
    """模拟真实用户浏览行为"""
    try:
        url = f"{BASE_URL}{page_num}"
        print(f"🌐 正在处理第 {page_num} 页", end='\r')
        
        # 访问页面
        driver.get(url)
        time.sleep(2)  # 等待初始加载
        
        # 模拟滚动到底部（触发懒加载）
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
        
        # 模拟人类浏览停顿
        time.sleep(random.uniform(3, 5))
        
        # 模拟中间滚动（确保触发所有懒加载）
        for _ in range(2):
            scroll_pos = random.randint(300, 1000)
            driver.execute_script(f"window.scrollTo(0, {scroll_pos})")
            time.sleep(1)
        
        return True
    except Exception as e:
        print(f"❌ 第 {page_num} 页出错: {str(e)}")
        return False

def main():
    print(f"🚀 启动CDN预热，共 {TOTAL_PAGES} 页")
    start_time = time.time()
    
    driver = setup_browser()
    try:
        for page in range(1, TOTAL_PAGES + 1):
            simulate_real_visit(driver, page)
            
            # 随机间隔防止被封
            if page % 10 == 0:
                time.sleep(random.uniform(5, 8))
            else:
                time.sleep(random.uniform(2, 4))
                
    finally:
        driver.quit()
        print(f"\n🎉 完成! 总耗时: {(time.time()-start_time)/60:.1f}分钟")

if __name__ == "__main__":
    main()