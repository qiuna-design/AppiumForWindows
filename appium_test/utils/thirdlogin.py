# coding:utf-8

#登录
class login():
    def __init__(self, driver):
        self.driver = driver

    #视屏-》我的-》自动登录微信
    def wx_login(wait):
        try:
            element = wait.until(lambda driver: driver.find_element_by_id('com.video.wallpaper:id/user_login_btn'))
        except:
            print "already login"
            pass
        else:
            if element is not None:
                login = driver.find_element_by_id('com.video.wallpaper:id/user_login_btn')
                login.click()
                try:
                    wx = driver.find_element_by_id('com.video.wallpaper:id/user_login_type_wx')
                    wx.click()
                    wx_user = driver.find_element_by_android_uiautomator('new UiSelector().className("android.widget.EditText").text("QQ号/微信号/Email")')
                    wx_user.send_keys('kaolaxiaowupo')
                    wx_password = driver.find_elements_by_xpath('//android.widget.EditText')[1] #list定位
                    wx_password.send_keys('kaolaxiaowupo123')
                    wx_login = driver.find_element_by_id('com.tencent.mm:id/b9r')
                    wx_login.click()
                except:
                    print "登录失败"

