#coding=utf-8
import time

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