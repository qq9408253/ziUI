import pytest,allure
from page.aikuai.aikuai import aikuai
from config.conf import ConfigManager

class TestSearch1:
    @pytest.fixture(scope='function', autouse=True)
    def open_baidu(self, drivers):
        """打开网址"""
        drivers.get(ConfigManager.aikuai)
        yield
        print("后置处理")

    @pytest.mark.parametrize("test_input,expected", [
        ("admin", "aippp"),
        ("qq949545", "fdfdfsdfsdf"),
        ("sdsads", "asdasdad"),
        ("admin", "ai00400040")
    ])
    def test_search2(self,drivers,test_input,expected):
        zhufeng = aikuai(drivers)
        zhufeng.input_demo.clear()
        zhufeng.input_demo = test_input
        zhufeng.input_click.clear()
        zhufeng.input_click = expected
        zhufeng.click_click_dianji
        assert zhufeng.lianjie_de == "已连接"


