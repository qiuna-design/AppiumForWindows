#coding=utf-8
"""
Project:登录页面LoginPage，实现元素定位，逻辑判断
"""

from Page.BasePage import BasePage
from appium.webdriver.common import mobileby
from utils.TestLog import TestLog
import time
from utils.keyboard import get_pay_keyboard_number_location

log = TestLog().logger

import sys
reload(sys)
sys.setdefaultencoding('utf-8')

class LoginPage(BasePage):
	""""LoginPage"""
	#页面元素定位
	by = mobileby.MobileBy() #使用By来做定位器，然后把定位器传给find_element方法
	mime_page = (by.ID,'com.happycfc.finance:id/navigation_mine') #我的按钮
	login_button = (by.ID,'com.happycfc.finance:id/btn_mine_login') #我的页面，立即登录按钮
	title = (by.ID, 'com.happycfc.finance:id/tvTitle')  # 退出登录弹框取消按钮

	username = (by.ID,'com.happycfc.finance:id/login_phoneno_edittext') #账号密码登录页面，用户名输入框
	#password = (by.ID,'com.happycfc.finance:id/login_custom_passwd_edittext') #账号密码登录页面，密码输入框
	password = (by.ID,'com.happycfc.finance:id/edit_text_bangbang_et')  # 账号密码登录页面，密码输入框
	sign = (by.ID,'com.happycfc.finance:id/login') #账号密码登录页面，登录按钮
	forgetpasswd  = (by.ID,'com.happycfc.finance:id/forgetpasswd') #账号密码登录页面，忘记密码按钮
	register = (by.ID,'com.happycfc.finance:id/register') #账号密码登录页面，立即注册按钮
	passwdBtn = (by.ID,'com.happycfc.finance:id/custom_passwdBtn') #账号密码登录页面，密码显示按钮

	quick_login_button = (by.ID,'com.happycfc.finance:id/login_quick_but')  # 登录页面，快捷免密登录按钮
	quick_username = (by.ID,'com.happycfc.finance:id/quick_phoneno_edittext') #快捷免密登录，手机号输入框
	verifycode = (by.ID,'com.happycfc.finance:id/quick_verifycode_edittext') #快捷免密登录，验证码输入框
	getverifycode = (by.ID,'com.happycfc.finance:id/quick_getverifycode_textview') #快捷免密登录，获取验证码按钮
	quick_login = (by.ID,'com.happycfc.finance:id/quick_login') #快捷免密登录，登录按钮

	#跳转快捷登录页面
	def to_quick_login_page(self):
		self.find_element(*LoginPage.quick_login_button).click()

	#设置用户名
	def set_username(self,username):
		self.send_keys(LoginPage.username, username)
		#self.find_id(LoginPage.username).send_keys(username)
	#设置密码---adb shell 命令输入密码
	def set_password(self,password):
		self.find_element(*LoginPage.passwdBtn).click()  # 密码显示按钮
		self.fast_input(LoginPage.password, password)
	#坐标点击输入密码
	def set_password_1(self,password):
		self.find_element(*LoginPage.passwdBtn).click() #密码显示按钮
		self.find_element(*LoginPage.password).click()

		#ls = get_pay_keyboard_number_location('D:\\python_workspace\\AppiumForWindows\\happycfctest\\utils\\keyboard_2.jpg', 'qwe')
		time.sleep(1)
		self.driver.tap([(90, 1237)], 500)  # 转数字键盘
		time.sleep(1)
		self.driver.tap([(40, 935)], 500)  # 数字1
		self.driver.tap([(110, 935)], 500)  # 数字2
		self.driver.tap([(180, 935)], 500)  # 数字3

		time.sleep(1)
		self.driver.tap([(90, 1237)], 500)  # 转字母键盘
		time.sleep(1)
		self.driver.tap([(70, 1030)], 500)  # 字母q
		self.driver.tap([(140, 1030)], 500)  # 字母w
		self.driver.tap([(210, 1030)], 500)  # 字母e
		time.sleep(1)
	#点击登录
	def click_sign(self):
		# 收起键盘
		self.back()
		self.find_element(*LoginPage.sign).click()

	#确认页面跳转正确
	def verify_page(self):
		try:
			if self.find_element(*LoginPage.title).text == (u"登录"):
				print("跳转登录页面成功")
				return True
		except Exception:
			log.info("跳转登录页面失败")
			self.take_screenShot(u"跳转登录页面失败")
			return False