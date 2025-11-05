#coding=utf-8
"""
Project:登录页面SetPage，实现元素定位，逻辑判断，
"""

from Page.BasePage import BasePage
from appium.webdriver.common import mobileby
from utils.TestLog import TestLog
import time

log = TestLog().logger

class SetPage(BasePage):
    # 页面元素定位
    by = mobileby.MobileBy()
    logout_button = (by.ID, 'com.happycfc.finance:id/set_logout')  # 退出登录按钮
    logout_bg = (by.ID, 'com.happycfc.finance:id/lLayout_bg')  # 退出登录弹框
    logout_sure_button = (by.ID, 'com.happycfc.finance:id/btn_pos')  # 退出登录弹框确认按钮
    logout_cancle_button = (by.ID, 'com.happycfc.finance:id/btn_neg')  # 退出登录弹框取消按钮
    title = (by.ID, 'com.happycfc.finance:id/tvTitle')  # 退出登录弹框取消按钮

    # 跳转我的页面
    def click_logout(self):
        # self.find_id(LoginPage.mime_page).click()
        self.find_element(*SetPage.logout_button).click()
    def logout_sure(self):
        try:
            self.find_element(*SetPage.logout_bg)
        except:
            print("没有登录退出弹框")
        else:
            self.find_element(*SetPage.logout_sure_button).click()

    def logout_cancle(self):
        try:
            self.find_element(*SetPage.logout_bg)
        except:
            print("没有登录退出弹框")
        else:
            self.find_element(*SetPage.logout_cancle_button).click()

    #确认页面跳转正确
    def verify_page(self):
        try:
            if self.find_element(*SetPage.title).text == "设置":
                print("跳转设置页面成功")
                return True
        except Exception:
            log.info("跳转设置页面失败")
            self.take_screenShot(u"跳转设置页面失败")
            return False