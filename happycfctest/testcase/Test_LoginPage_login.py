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
    desired_caps['platformName'] = platformName  # 设置平台
    desired_caps['platformVersion'] = platformVersion  # 系统版本
    desired_caps['deviceName'] = deviceName  # 设备id
    desired_caps['autoLaunch'] = 'true'  # 是否自动启动
    # desired_caps['app'] = PATH(app) #安装包路径，放在该py文件的目录下
    desired_caps['appPackage'] = appPackage  # 包名
    desired_caps['appActivity'] = appActivity  # 启动的activity
    desired_caps['noReset'] = True
    #desired_caps['automationName'] = "uiautomator2" #Android版本7.0以上定位不到元素，解决办法
    driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)
    waitFor(5)
    return driver
#强制等待函数
def waitFor(t):
	time.sleep(t)

if __name__ == '__main__':
    #driver = connect('Android', '7.0', 'SM-G9280', 'com.happycfc.finance', '.splash.SplashActivity')
    driver = connect('Android', '6.0', 'vivo Y67A', 'com.happycfc.finance', '.splash.SplashActivity')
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
    else:
        for i in [1, 2, 3]:
            driver.find_element_by_id("com.android.packageinstaller:id/permission_allow_button").click()
            time.sleep(2)
    #引导页
    try:
        element = driver.find_element_by_id("com.happycfc.finance:id/tvTitle")
    except Exception, e:
        print e
        print "not first start app"
    if element is None:
        for i in [1, 2]:
            wait = WebDriverWait(driver, 5)
            wait.until(lambda driver: driver.find_element_by_class_name("android.widget.ImageView"))
            swipe = AllSwipe(driver)
            swipe.swipeLeft(1000)
            time.sleep(2)
        wait = WebDriverWait(driver, 5)
        try:
            wait.until(lambda driver: driver.find_element_by_id("com.happycfc.finance:id/guide_button"))
        except Exception, e:
            print e
        else:
            driver.find_element_by_id("com.happycfc.finance:id/guide_button").click()

    #我的
    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_element_by_id('com.happycfc.finance:id/navigation_mine'))
    #wait.until(lambda driver: driver.find_elements_by_id('com.happycfc.finance:id/tv_home_loan'))
    element = driver.find_element_by_id("com.happycfc.finance:id/navigation_mine")
    element.click()

    #登录
    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_element_by_id('com.happycfc.finance:id/btn_mine_login'))
    driver.find_element_by_id("com.happycfc.finance:id/btn_mine_login").click()


    # 输入用户名、密码

    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_element_by_id('com.happycfc.finance:id/login_phoneno_edittext'))
    element = driver.find_element_by_id("com.happycfc.finance:id/login_phoneno_edittext")
    element.click()
    element.send_keys("15600000032")

    #密码显示按钮
    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_element_by_id('com.happycfc.finance:id/custom_passwdBtn'))
    element = driver.find_element_by_id("com.happycfc.finance:id/custom_passwdBtn")
    element.click()
    """
    #密码输入
    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_element_by_id('com.happycfc.finance:id/login_custom_passwd_edittext'))
    element = driver.find_element_by_id("com.happycfc.finance:id/login_custom_passwd_edittext")
    element.click()
    element.send_keys("123asd")
    #密码输入
    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_element_by_id('com.happycfc.finance:id/edit_text_bangbang_et'))
    element = driver.find_element_by_id("com.happycfc.finance:id/edit_text_bangbang_et")
    element.click()
    #element.send_keys("123asd")
    driver.keyevent()
    element.sendKeyEvent(9)
    element.sendKeyEvent(10)
    """
    #输入密码
    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_element_by_id('com.happycfc.finance:id/edit_text_bangbang_et'))
    element = driver.find_element_by_id("com.happycfc.finance:id/edit_text_bangbang_et")
    element.click()
    time.sleep(1)
    driver.tap([(90, 1237)], 500) #转数字键盘
    time.sleep(1)
    driver.tap([(40, 935)], 500) #数字q
    driver.tap([(110, 935)], 500)  # 数字w
    driver.tap([(180, 935)], 500)  # 数字e

    time.sleep(1)
    driver.tap([(90, 1237)], 500)  # 转字母键盘
    time.sleep(1)
    driver.tap([(40, 935)], 500)  # 数字1
    driver.tap([(110, 935)], 500)  # 数字2
    driver.tap([(180, 935)], 500)  # 数字3
    #收起键盘
    #driver.hide_keyboard()
    driver.keyevent(4)
    #登录按钮
    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_element_by_id('com.happycfc.finance:id/login'))
    element = driver.find_element_by_id("com.happycfc.finance:id/login")
    element.click()
