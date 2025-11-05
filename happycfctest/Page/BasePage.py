#coding=utf-8
"""
封装所有页面的公共方法。
例如：在__init__中定义Driver
重写find_element方法（使用显示等待+异常判断（是否找到目标元素））
重写send_keys，封装一个判断安卓toast的方法供调用
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from utils.TestLog import TestLog
import time
import subprocess
import os
from utils import BaseMonitor

log = TestLog().logger

class BasePage(object):
    """basepage封装所有页面都公用的方法，例如driver"""
    #初始化driver\
    #实例化basepage类时，最先执行的就是__init__方法，该方法的入参其实就是basepage类的入参
    #__init__方法不能有返回值，只能返回none
    #self只实例本身，相较于类page而言
    def __init__(self, appiumdriver):
        self.driver = appiumdriver
        self.log = TestLog().getlog()

    #重写元素定位方法
    def find_element(self, *loc):  # *loc任意数量的位置参数（带单个星号参数）
        try:
            WebDriverWait(self.driver, 10, 0.5).until(EC.visibility_of_element_located(loc))
            #WebDriverWait(self.driver, 10).until(lambda driver: driver.find_element_by_id(*loc))
            return self.driver.find_element(*loc)
        except Exception as msg:
            log.info("%s 页面中未能找到 %s 元素" % (self, loc))
            log.info("异常原因 [ %s ],id定位元素失败" % msg)
            self.take_screenShot("%s 页面中未能找到 %s 元素" % (self, loc))

    # 重写多个元素定位方法
    def find_elements(self, *loc):
        try:
            WebDriverWait(self.driver, 10, 0.5).until(EC.visibility_of_element_located(loc))
            return self.driver.find_elements(*loc)
        except Exception as msg:
            log.info("%s 页面中未能找到 %s 元素" % (self, loc))
            log.info("异常原因 [ %s ],id定位元素失败" % msg)
            self.take_screenShot("%s 页面中未能找到 %s 元素" % (self, loc))

    # 重写send_keys
    def send_keys(self, loc, value, clear_first=True, click_first=True):
        try:
            #loc = getattr(self, "_%s" % loc)  # getattr相当于实现self.loc
            if click_first:
                self.find_element(*loc).click()
            if clear_first:
                self.find_element(*loc).clear()
                self.find_element(*loc).send_keys(value)
        except AttributeError:
            log.info("%s 页面中未能找到 %s 元素" % (self, loc))
            self.take_screenShot("%s 页面中未能找到 %s 元素" % (self, loc))

    # 封装判断是否存在toast消息，存在返回True,不存在返回False
    def is_toast_exist(self, text):
        '''is toast exist, return True or False
            Agrs:
            - driver - 传driver
              text   - 页面上看到的文本内容
            - timeout - 最大超时时间，默认30s
            - poll_frequency  - 间隔查询时间，默认0.5s查询一次
            :Usage:
             is_toast_exist(driver, "看到的内容")
        '''
        try:
            toast_loc = (By.XPATH, ".//*[contains(@text,'%s')]" % text)
            WebDriverWait(self.driver, 20, 0.01).until(EC.presence_of_element_located(toast_loc))
            return True
        except Exception as e:
            print(e)
            return False


    def fast_input(self, loc, str):
        """appium输入过慢，采用adb方式快速输入，解决send_key不能输入问题"""
        #x = subprocess.check_output('adb devices', shell=True).split('\n')[1][:-7]
        #log.info("x为%s" % x)
        self.find_element(*loc).click()
        time.sleep(0.3)

        devices = BaseMonitor.get_devices()
        device = devices[0]
        cmd1 = 'D:\\android-sdk-windows\\platform-tools\\adb.exe -s '
        cmd = cmd1 + device + ' shell input text %s' % (str)
        print(cmd)

        subprocess.Popen(cmd, shell=True)
        #os.popen('adb -s 0416048013250402 shell input text %s' % (str))
        time.sleep(0.5)

    #封装截图函数
    def take_screenShot(self, name="takeShot"):
        '''
        method explain:获取当前屏幕的截图
        parameter explain：【name】 截图的名称
        Usage:
            device.take_screenShot(u"个人主页")   #实际截图保存的结果为：2018-01-13_17_10_58_个人主页.png
        '''
        day = time.strftime("%Y-%m-%d", time.localtime(time.time()))
        fq = "..\\logs\\screenShots\\" + day
        # fq =os.getcwd()[:-4] +'screenShots\\'+day    根据获取的路径，然后截取路径保存到自己想存放的目录下
        tm = time.strftime("%Y-%m-%d_%H_%M_%S", time.localtime(time.time()))
        type = '.png'
        filename = ""
        if os.path.exists(fq):
            filename = fq + "\\" + tm + "_" + name + type
        else:
            os.makedirs(fq)
            filename = fq + "\\" + tm + "_" + name + type
        # c = os.getcwd()
        # r"\\".join(c.split("\\"))     #此2行注销实现的功能为将路径中的\替换为\\
        self.driver.get_screenshot_as_file(filename)

    #返回键
    def back(self):
        self.driver.keyevent(4)

    def switch_h5(self):
        self.driver.execute(MobileCommand.SWITCH_TO_CONTEXT, {"name": "WEBVIEW_com.weizq"})

    def switch_app(self):
        self.driver.execute(MobileCommand.SWITCH_TO_CONTEXT, {"name": "NATIVE_APP"})