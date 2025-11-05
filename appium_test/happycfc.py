#coding:utf-8
from appium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
import os
import time
from utils.swipe import AllSwipe


#Capability读取配置文件，保持数据的灵活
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
	driver = webdriver.Remote('http://localhost:%s/wd/hub', desired_caps) % port
	waitFor(5)
	return driver

#强制等待函数
def waitFor(t):
	time.sleep(t)

if __name__ == '__main__':
    driver = connect('Android', '7.0', 'SM-G9280', 'com.happycfc.finance', '.splash.SplashActivity ')
    #driver = connect('Android', '7.0', 'SM-G9280', 'com.happycfc.finance', '.main.MainActivity')
    time.sleep(2)
    #driver.back()
    #wait = WebDriverWait(driver, 60)
    #wait.until(lambda driver: driver.find_elements_by_id('com.happycfc.finance:id/navigation_home'))

    #(多个)权限弹框，点击允许
    try:
        wait = WebDriverWait(driver, 5)
        element = wait.until(lambda driver: driver.find_elements_by_id('com.android.packageinstaller:id/permission_message'))
    except Exception,e:
        print e
        print "not first start app"
        return True
    else:
        while element is not None:
            driver.find_element_by_id("com.android.packageinstaller:id/permission_allow_button").click()
            wait = WebDriverWait(driver, 5)
            element = wait.until(lambda driver: driver.find_elements_by_id('com.android.packageinstaller:id/permission_message'))

    #引导页
    for i in [1, 2]:
        wait = WebDriverWait(driver, 5)
        wait.until(lambda driver: driver.find_element_by_class_name("android.widget.ImageView"))
        swipe = AllSwipe(driver)
        swipe.swipeLeft(1000)
        time.sleep(2)
    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_element_by_id("com.happycfc.finance:id/guide_button"))
    driver.find_element_by_id("com.happycfc.finance:id/guide_button").click()

    #我的
    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_elements_by_id('com.happycfc.finance:id/navigation_mine'))
    driver.find_element_by_id("com.happycfc.finance:id/navigation_mine").click()

    #登录
    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_elements_by_id('com.happycfc.finance:id/btn_mine_login'))
    driver.find_element_by_id("com.happycfc.finance:id/btn_mine_login").click()
