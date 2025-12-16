import time
import random
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# 配置参数
BASE_URL = "https://www.thenaturalsapphirecompany.com/all-sapphires/?page="
TOTAL_PAGES = 340
VIEWPORT_SIZE = {'width': 1440, 'height': 900}
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"

def setup_browser():
    """配置浏览器实例（绕过检测）"""
    chrome_options = Options()
    
    # 基础设置
    chrome_options.add_argument(f"--window-size={VIEWPORT_SIZE['width']},{VIEWPORT_SIZE['height']}")
    chrome_options.add_argument(f"user-agent={USER_AGENT}")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-extensions")
    
    # 关键反检测设置
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option("useAutomationExtension", False)
    
    # 无头模式（可选）
    # chrome_options.add_argument("--headless")
    
    # 使用自动管理的 ChromeDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # 移除 navigator.webdriver 标志
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    return driver

def human_like_interaction(driver):
    """模拟人类操作（鼠标移动、滚动）"""
    try:
        # 随机滚动
        for _ in range(random.randint(2, 4)):
            scroll_pos = random.randint(200, 1000)
            driver.execute_script(f"window.scrollTo(0, {scroll_pos})")
            time.sleep(random.uniform(0.5, 1.5))
        
        # 随机鼠标移动
        action = ActionChains(driver)
        action.move_by_offset(
            random.randint(10, 50), 
            random.randint(10, 50)
        ).perform()
        time.sleep(random.uniform(0.2, 0.8))
        
    except Exception as e:
        print(f"⚠️ 交互模拟出错: {str(e)}")

def handle_captcha(driver):
    """尝试处理验证码（如有）"""
    try:
        captcha = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "captcha-element"))
        )
        if captcha:
            print("🛑 检测到验证码，请手动处理！")
            input("按回车继续...")
            return True
    except:
        return False

def simulate_real_visit(driver, page_num):
    """模拟真实用户访问"""
    try:
        url = f"{BASE_URL}{page_num}"
        print(f"🌐 正在处理第 {page_num}/{TOTAL_PAGES} 页", end='\r')
        
        # 访问页面
        driver.get(url)
        time.sleep(random.uniform(2, 4))  # 初始加载
        
        # 检查验证码
        if handle_captcha(driver):
            driver.get(url)  # 重新加载
            
        # 模拟人类交互
        human_like_interaction(driver)
        
        # 滚动到底部（触发懒加载）
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
        time.sleep(random.uniform(3, 6))
        
        return True
    
    except Exception as e:
        print(f"❌ 第 {page_num} 页出错: {str(e)}")
        return False

def main():
    print(f"\n🚀 启动CDN预热，共 {TOTAL_PAGES} 页")
    start_time = time.time()
    
    driver = setup_browser()
    try:
        for page in range(1, TOTAL_PAGES + 1):
            success = simulate_real_visit(driver, page)
            
            # 随机间隔防止被封
            if page % 10 == 0:
                sleep_time = random.uniform(8, 15)  # 每10页长间隔
            else:
                sleep_time = random.uniform(3, 7)
            
            time.sleep(sleep_time)
            
    except KeyboardInterrupt:
        print("\n🛑 用户中断操作")
    finally:
        driver.quit()
        print(f"\n🎉 完成! 总耗时: {(time.time()-start_time)/60:.1f}分钟")

if __name__ == "__main__":
    main()