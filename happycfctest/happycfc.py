#coding:utf-8
from selenium.webdriver.support.ui import WebDriverWait
import os
import time
from utils.swipe import AllSwipe
from utils.connect import connect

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
        element = wait.until(lambda driver: driver.find_element_by_id('com.android.packageinstaller:id/permission_message'))
    except :
        print ("already login")
    else:
        while element is not None:
            driver.find_element_by_id("com.android.packageinstaller:id/permission_allow_button").click()
            try:
                wait = WebDriverWait(driver, 5)
                element = wait.until(lambda driver: driver.find_element_by_id('com.android.packageinstaller:id/permission_message'))
            except:
                print("没有权限弹框")
                break

    #引导页
    swipe = AllSwipe(driver)
    flag = swipe.findLocal('left','com.happycfc.finance:id/guide_button')
    if flag is True:
        driver.find_element_by_id("com.happycfc.finance:id/guide_button").click()

    #我的
    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_elements_by_id('com.happycfc.finance:id/navigation_mine'))
    driver.find_element_by_id("com.happycfc.finance:id/navigation_mine").click()

    #登录
    wait = WebDriverWait(driver, 5)
    wait.until(lambda driver: driver.find_elements_by_id('com.happycfc.finance:id/btn_mine_login'))
    driver.find_element_by_id("com.happycfc.finance:id/btn_mine_login").click()
