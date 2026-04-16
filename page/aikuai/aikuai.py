from page.base import *
class aikuai(PageObject):
    "账号框"
    input_demo = PageElement(xpath="""//*[@id="usernameIpt"]""")
    "密码框"
    input_click= PageElement(xpath="""//*[@id="app"]/div/div[2]/form/ul/li[3]/div/input""")
    "登录按钮"
    test_demo = PageElement(xpath="""//*[@id="app"]/div/div[2]/form/ul/li[4]/button""")
    "已连接"
    lianjie = PageElement(xpath="""//*[@id="fantasyMenu"]/div[4]/div[2]/div/div/div/div[1]/div[1]/div/dd/p[2]/span[1]""")

    @property
    def click_click_dianji(self):
        """点击登录"""
        return self.test_demo.click()

    @property
    def lianjie_de(self):
        """返回已连接文本"""
        return self.lianjie.text