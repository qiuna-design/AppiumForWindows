#coding:utf-8
from appium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
import os
import time
from swipe import AllSwipe


#读取配置文件，保持数据的灵活
def connect(platformName,platformVersion,deviceName,appPackage,appActivity):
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

if __name__ == '__main__':
    driver = connect('Android', '6.0.1', 'SM-G930V', 'com.hola.launcher', 'com.hola.launcher.Launcher')
    time.sleep(2)
    driver.back()
    wait = WebDriverWait(driver, 60)
    wait.until(lambda driver: driver.find_elements_by_class_name('android.view.View'))
    # for i in range(100):
    #     driver.find_elements_by_class_name('android.view.View')[14].click() #点击boost
    #     time.sleep(10)
    #     driver.back()

    for i in range(100):
        time.sleep(1)
        swipe = AllSwipe(driver)
        swipe.swipeUp(1000)
        time.sleep(2)
        driver.back()
