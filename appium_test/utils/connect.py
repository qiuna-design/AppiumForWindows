#coding=utf-8
from appium import webdriver
import os
import unittest
import time

#读取配置文件，保持数据的灵活
def test_connect(platformName,platformVersion,deviceName,appPackage,appActivity):
	PATH = lambda p: os.path.abspath(os.path.join(os.path.dirname(__file__), p))
	desired_caps = {}
	desired_caps['platformName'] = platformName #设置平台
	desired_caps['platformVersion'] = platformVersion #系统版本
	desired_caps['deviceName'] = deviceName #设备id
	desired_caps['autoLaunch'] = 'true' #是否自动启动
	#desired_caps['app'] = PATH(app) #安装包路径，放在该py文件的目录下
	desired_caps['appPackage'] = appPackage #包名
	desired_caps['appActivity'] = appActivity #启动的activity
	driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)
	waitFor(5)
	return driver

#强制等待函数
def waitFor(t):
	time.sleep(t)

#隐式等待
def implicit_for_wait(t):
	driver = test_connect(platformName,platformVersion,deviceName,app,appPackage,appActivity)
	driver.implicitly_wait(t)

#显示等待
def wait(t):
	driver = test_connect(platformName,platformVersion,deviceName,app,appPackage,appActivity)
	WebDriverWait(driver, 0.5)

if __name__ == '__main__':
    unittest.main()