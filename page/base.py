from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from common.element_Center import element_center

_LOCATOR_MAP = {
    'xpath': By.XPATH,
    'id': By.ID,
    'tag_name': By.TAG_NAME,
    'name': By.NAME,
    'css': By.CSS_SELECTOR,
    'class1': By.CLASS_NAME
}

class PageObject(object):
    def __init__(self, webdriver: object):
        """接收driver"""
        self.w = webdriver
class PageElement(object):
    def __init__(self, context=False, **kwargs):
        """处理传进来的元素定位键值对，让(id='kw')变成（By.id, 'kw'）"""
        if not kwargs:
            raise ValueError("Please specify a locator")
        if len(kwargs) > 1:
            raise ValueError("Please specify only one locator")
        k, v = next(iter(kwargs.items()))  # 使用了迭代器，生成器来让(id='kw')变成By.id, 'kw'两个单独的参数
        self.locator = (_LOCATOR_MAP[k], v)
        self.has_context = bool(context)
    def __get__(self, instance, owner, context=None):
        """实现元素定位find_element()"""
        if not instance:
            return None

        if not context and self.has_context:
            return lambda ctx: self.__get__(instance, owner, context=ctx)

        if not context:
            context = instance.w
        return element_center(context,WebDriverWait(context, 5, 1).until(lambda x: x.find_element(*self.locator)))

    def __set__(self, instance, value):
        """实现往元素中写入东西，send_keys()"""
        if self.has_context:
            raise ValueError("Sorry, the set descriptor doesn't support elements with context.")
        elem = self.__get__(instance, instance.__class__)
        if not elem:
            raise ValueError("Can't set value, element not found")
        elem.send_keys(value)
class PageElements(object):
    def __init__(self, context=False, **kwargs):
        if not kwargs:
            raise ValueError("Please specify a locator")
        if len(kwargs) > 1:
            raise ValueError("Please specify only one locator")
        k, v = next(iter(kwargs.items()))
        self.locator = (_LOCATOR_MAP[k], v)
        self.has_context = bool(context)

    def find(self, context):
        try:
            ele = WebDriverWait(context, 3, 1).until(lambda x: x.find_elements(*self.locator))
            #element_center(context,ele)
            print(ele)

        except NoSuchElementException:
            return None
        except TimeoutException:
            return None
        else:
            return ele

    def __get__(self, instance, owner, context=None):
        if not instance:
            return None

        if not context and self.has_context:
            return lambda ctx: self.__get__(instance, owner, context=ctx)

        if not context:
            context = instance.w

        return self.find(context)

    def __set__(self, instance, value):
        if self.has_context:
            raise ValueError("Sorry, the set descriptor doesn't support elements with context.")
        elem = self.__get__(instance, instance.__class__)
        if not elem:
            raise ValueError("Can't set value, element not found")
        elem.send_keys(value)
page_element = PageElement
page_elements = PageElements
