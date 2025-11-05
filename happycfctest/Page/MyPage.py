#coding=utf-8
"""
Project:登录页面MyPage，实现元素定位，逻辑判断，
"""

from Page.BasePage import BasePage
from appium.webdriver.common import mobileby
from utils.TestLog import TestLog
import time

log = TestLog().logger

class MyPage(BasePage):
    # 页面元素定位
    by = mobileby.MobileBy()
    mime_page = (by.ID, 'com.happycfc.finance:id/navigation_mine')  # 我的按钮
    login_button = (by.ID, 'com.happycfc.finance:id/btn_mine_login')  # 我的页面，立即登录按钮
    set_button = (by.ID, 'com.happycfc.finance:id/btnRight') # 我的页面，设置按钮
    user_info = (by.ID, 'com.happycfc.finance:id/rl_mine_user_info')  # 我的页面，登录成功后，用户名
    # 跳转我的页面
    def to_mime_page(self):
        # self.find_id(LoginPage.mime_page).click()
        self.find_element(*MyPage.mime_page).click()

    # 跳转登录页面，默认账号密码输入页面
    def to_login_page(self):
        self.find_element(*MyPage.login_button).click()

    # 跳转设置页面
    def to_set_page(self):
        self.find_element(*MyPage.set_button).click()

    #确认页面跳转正确
    def verify_page(self):
        try:
            if self.find_element(*MyPage.set_button).is_displayed():  # 判断是都还有设置按钮，如果有result为False否则为Ture
                print("跳转我的页面成功")
                return True
        except Exception:
            log.info("跳转我的页面失败")
            self.take_screenShot(u"跳转我的页面失败")
            return False
    #登录成功
    def verify_login(self):
        try:
            if self.find_element(*MyPage.user_info).is_displayed():  # 判断是都还有设置按钮，如果有result为False否则为Ture
                print("登录成功")
                return True
        except Exception:
            log.info("登录失败")
            self.take_screenShot(u"登录失败")
            return False