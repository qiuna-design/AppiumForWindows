#coding=utf-8
"""
Project:登录页面测试用例Test_Login
"""

from appium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
import unittest
import sys
import time
import ddt
import thread
from utils import BaseMonitor
sys.path.append('D:\python_workspace\AppiumForWindows\happycfctest')
from utils.driver import Driver
from utils.TestLog import TestLog
from utils.swipe import AllSwipe
from utils.ExcellData import excel

from Page.LoginPage import LoginPage
from Page.MyPage import MyPage
from Page.SetPage import SetPage

log = TestLog().logger
# 测试数据
excel_data = excel()
testdata = excel_data.get_list('userData')

"""登录测试用例"""
@ddt.ddt
class Test_Login(unittest.TestCase):
    """登录测试用例"""
    @classmethod
    def setUpClass(cls):
        print("------------------setUp Test-----------------------")
        dr = Driver('Android', '6.0', 'vivo Y67A', 'com.happycfc.finance', '.splash.SplashActivity')
        #dr = Driver('Android', '7.0', 'SM-G9280', 'com.happycfc.finance', '.splash.SplashActivity')
        dr.connect()
        cls.driver = dr.getDriver()
        # 实例化
        # 每子页面的page类都继承了basepage父类，而basepage父类需要传入driver来初始化，所以子类也需传driver来实例化
        cls.LoginPage = LoginPage(cls.driver)
        cls.MyPage = MyPage(cls.driver)
        cls.SetPage = SetPage(cls.driver)

    # 执行完了
    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        print("-------------------- Byebye ----------------------- ")

    @ddt.data(*testdata)
    def test_01_login_pwd(self, data):
        print 'username:' + data['username'] + ',password:' + data['password']
        """用户名密码登录"""
        #跳转我的页面
        self.MyPage.to_mime_page()
        #self.MyPage.take_screenShot(u"我的页面")

        #跳转登录页面
        self.MyPage.to_login_page()
        self.assertTrue(self.LoginPage.verify_page(), msg="跳转登录页面失败")
        #self.MyPage.take_screenShot(u"登录页面")

        #输入用户名
        self.LoginPage.set_username(data['username'])
        #输入密码
        self.LoginPage.set_password(data['password'])
        #点击登录按钮
        self.LoginPage.click_sign()
        time.sleep(1)
        self.MyPage.to_mime_page()
        self.assertTrue(self.MyPage.verify_login(), msg="用户名密码登录失败")

        """退出登录"""
        #跳转我的页面
        self.MyPage.to_mime_page()
        #跳转设置页面
        self.MyPage.to_set_page()
        self.assertTrue(self.SetPage.verify_page(), msg="跳转设置页面失败")
        #点击退出登录按钮
        self.SetPage.click_logout()
        self.SetPage.logout_sure()
        #flag = self.SetPage.is_toast_exist("退出成功")
        self.assertTrue(self.MyPage.verify_page(), msg="退出登录失败")

        print "%s: %s" % ('执行用例', time.ctime(time.time()))

    #def test_02_logout(self):


if __name__ == '__main__':
    unittest.main()


