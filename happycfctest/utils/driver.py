#coding=utf-8
"""
driver 负责连接手机，并启动测试app，
定义connect函数连接手机和appium服务端、getDriver函数返回driver。
在初始化方法中定义desired_caps配置信息
"""

#coding=utf-8
from appium import webdriver
import os
from utils.TestLog import TestLog
from  selenium.common.exceptions import WebDriverException
from  selenium.common import exceptions
log = TestLog().logger

class Driver(object):
	def __init__(self,platformName,platformVersion,deviceName,appPackage,appActivity):
		self.desired_caps = {}
		self.desired_caps['platformName'] = platformName  # 设置平台
		self.desired_caps['platformVersion'] = platformVersion  # 系统版本
		self.desired_caps['deviceName'] = deviceName  # 设备id
		self.desired_caps['autoLaunch'] = 'true' #是否自动启动
		# self.desired_caps['app'] = PATH(app) #安装包路径，放在该py文件的目录下
		self.desired_caps['appPackage'] = appPackage  # 包名
		self.desired_caps['appActivity'] = appActivity  # 启动的activity
		#self.desired_caps["unicodeKeyboard"] = True # 支持汉字
		#self.desired_caps["resetKeyboard"] = True
		#self.desired_caps['automationName'] = "uiautomator2"  # Android版本7.0以上定位不到元素，解决办法
		self.desired_caps['noReset'] = True # 不需要每次都安装apk
		self.log = TestLog().getlog()

	def connect(self):
		url = 'http://localhost:4723/wd/hub'
		try:
			global dr
			self.driver = webdriver.Remote(url, self.desired_caps)
			self.driver.implicitly_wait(30)
			#self.log.info("appium 启动成功")
			print("appium 启动成功")
		except Exception:
			#self.log.info("appium 启动失败")
			log.error("appium 启动失败")
			os.popen("taskkill /f /im adb.exe")
			raise

	def getDriver(self):
		return self.driver
