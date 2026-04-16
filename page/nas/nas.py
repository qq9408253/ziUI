from page.base import *
class nas(PageObject):
    "高级按钮"
    input_demo = PageElement(xpath="""//*[@id="details-button"]""")
    "继续访问"
    input_click= PageElement(xpath="""//*[@id="proceed-link"]""")
    "输入账号"
    test_demo = PageElement(xpath="""//*[@id="dsm-user-fieldset"]/div/div/div[1]/input""")
    "点击确认账号"
    lianjie = PageElement(xpath="""//*[@id="sds-login-vue-inst"]/div/span/div/div[2]/div[2]/div/div[3]/div[2]/div/div[2]/div[3]/div[1]""")
    "输入密码"
    mima = PageElement(xpath="""//*[@id="dsm-pass-fieldset"]/div[1]/div/div[1]/input""")
    "点击登录"
    denglu = PageElement(xpath="""//*[@id="sds-login-vue-inst"]/div/span/div/div[2]/div[2]/div/div[3]/div[2]/div/div[2]/div[1]/div[4]""")

    @property
    def input_demo_clack(self):
        """点击高级按钮"""
        return self.input_demo.click()
    @property
    def input_click_clack(self):
        """点击继续访问"""
        return self.input_click.click()
    @property
    def lianjie_clack(self):
        """点击确认账号"""
        return self.lianjie.click()
    @property
    def denglu_clack(self):
        """点击登录"""
        return self.denglu.click()
