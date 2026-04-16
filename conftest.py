#!/usr/bin/env python3
# -*- coding:utf-8 -*-
import pytest
from selenium import webdriver
from common.options_chrome import options
from selenium.webdriver.chrome.service import Service

# 全局浏览器对象
@pytest.fixture(scope='function', autouse=True)
def drivers():
    driver = webdriver.Chrome(service=Service(executable_path=r'drive/chromedriver.exe'),options=options())
    driver.maximize_window()
    yield driver
    driver.quit()












# @test_pytest.fixture(scope='session', autouse=True)
# def drivers():
#     global driver
#     option = Options()
#     # 无头模式
#     option.add_argument('--headless')
#     # 沙盒模式运行
#     option.add_argument('--no-sandbox')
#     # 大量渲染时候写入/tmp而非/dev/shm
#     option.add_argument('disable-dev-shm-usage')
#     # 指定驱动路径
#     driver = webdriver.Chrome(chrome_options=option)
#
#     yield driver
#     driver.quit()


# @test_pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item):
#     """
#     当测试失败的时候，自动截图
#     :param item:
#     """
#     pytest_html = item.config.pluginmanager.getplugin('html')
#     outcome = yield
#     report = outcome.get_result()
#     report.description = str(item.function.__doc__)
#     extra = getattr(report, 'extra', [])
#
#     if report.when == 'call' or report.when == "setup":
#         xfail = hasattr(report, 'wasxfail')
#         if (report.skipped and xfail) or (report.failed and not xfail):
#             file_name = report.nodeid.replace("::", "_") + ".png"
#             screen_img = _capture_screenshot()
#             if file_name:
#                 html = '<div><img src="data:image/png;base64,%s" alt="screenshot" style="width:1024px;height:768px;" ' \
#                        'onclick="window.open(this.src)" align="right"/></div>' % screen_img
#                 extra.append(pytest_html.extras.html(html))
#         report.extra = extra
#
#
# def pytest_html_results_table_header(cells):
#     cells.insert(1, html.th('用例名称'))
#     cells.insert(2, html.th('Test_nodeid'))
#     cells.pop(2)
#
#
# def pytest_html_results_table_row(report, cells):
#     cells.insert(1, html.td(report.description))
#     cells.insert(2, html.td(report.nodeid))
#     cells.pop(2)
#
#
# def pytest_html_results_table_html(report, data):
#     if report.passed:
#         del data[:]
#         data.append(html.div('通过的用例未捕获日志输出.', class_='empty log'))
#
#
# def _capture_screenshot():
#     '''
#     截图保存为base64
#     :return:
#     '''
#     return driver.get_screenshot_as_base64()
