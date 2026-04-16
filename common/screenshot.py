import time
# 获取当前时间戳（秒）
timestamp = time.time()
def screenshot(driver):
    driver.save_screenshot(f"D:\py\ziUI\screenshots\\{timestamp}.png")