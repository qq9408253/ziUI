from time import sleep

import pytest,allure
from page.nas.nas import nas
from config.conf import ConfigManager

class TestSearch1:
    @pytest.fixture(scope='function', autouse=True)
    def open_baidu(self, drivers):
        """打开网址"""
        drivers.get(ConfigManager.nas)
        yield
        print("后置处理")

    @pytest.mark.parametrize("test_input,expected", [
        ("qq9408253", "Ai00400040"),
    ])
    def test_search2(self,drivers,test_input,expected):
        zhufeng = nas(drivers)
        #点击继续
        zhufeng.input_demo_clack
        #点击继续
        zhufeng.input_click_clack
        #输入账号
        zhufeng.test_demo = test_input
        #点击确认账号
        zhufeng.lianjie_clack
        #输入密码
        zhufeng.mima = expected
        #确认密码,点击登录
        zhufeng.denglu_clack
        sleep(20)


