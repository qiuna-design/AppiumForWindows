#coding=utf-8
from appium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from appium.webdriver.common.touch_action import TouchAction
import time
import sys
import os
import logging
import logging.config

import unittest

# desired_caps = {}
# desired_caps['platformName'] = 'Android'
# desired_caps['platformVersion'] = '5.0.2'
# #desired_caps['deviceName'] = 'Android Emulator'
# desired_caps['deviceName'] = 'Aqua Ace'
# desired_caps['appPackage'] = 'com.videoscreen'
# desired_caps['appActivity'] = 'com.videoscreen.MainActivity'
#desired_caps['unicodekeyboard'] = 'True'
#desired_caps['resetkeyboard'] = 'True'

#读取配置文件，保持数据的灵活
def Connect(platformName,platformVersion,deviceName,appPackage,appActivity):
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
	driver = testConnect(platformName,platformVersion,deviceName,app,appPackage,appActivity)
	driver.implicitly_wait(t)

#显示等待
def wait(t):
	driver = testCase(platformName,platformVersion,deviceName,app,appPackage,appActivity)
	WebDriverWait(driver, 0.5)

'''
#内嵌H5定位
def testCase(view):
	time.sleep(20)
	webview = driver.contexts #获取当前页面所有的contexts
	print webview
	if view == 'WEBVIEW':
		# 在获取到的contexts list里面去挨个循环
		for context in webview:
			if 'WEBVIEW' in context:
				self.driver.switch_to.context(context)
				break
	else if view == 'NATIVE':
		# 在获取到的contexts list里面去挨个循环
		for context in webview:
			if 'NATIVE' in context:
				self.driver.switch_to.context(context)
				break
	# 当切换后我们就可以像定位web一样进行定位
	self.driver.find_element_by_link_text('PHP').click()
'''
'''
#九宫格解锁（解锁解的是app里面的密码锁，不是手机密码）
action = TouchAction(driver)
action \
	.press(x=217, y=600) \
	.move_to(x=0, y=150) \ #move_to里是相对上一个点的移动坐标
	.wait(1000) \
	.move_to(x=0, y=150) \
	.wait(1000) \
	.move_to(x=113, y=0) \
	.move_to(x=113, y=0) \
	.release()
action.perform()
'''
#视屏-》我的-》自动登录微信
def wx_login():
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

#等待加载元素，可以同时等待两个元素
def wait_get_element_by_id(ids,time_out):
	while time_out > 0:
		for id in ids:
			try:
				ele = driver.find_element_by_id(id)
			except:
				continue
			else:
				try:
					if ele.is_displayed():
						return ele
				except:
					continue

		time_out = time_out - 0.3
		time.sleep(0.3)

	return None

# 获取屏幕大小
def getSize():
	x = driver.get_window_size()['width']
	y = driver.get_window_size()['height']
	return (x, y)

# 向上滑动
def swipeUp(t):
	l = getSize()
	x1 = int(l[0] * 0.5)
	y1 = int(l[1] * 0.9)
	y2 = int(l[1] * 0.01)
	driver.swipe(x1, y1, x1, y2, t)
	time.sleep(5)

PATH = lambda p: os.path.abspath(p)

#截图
def getScreenShot():
	path = PATH('%s/screenshot/' %os.getcwd())
	if not os.path.isdir(path):
		os.mkdir(path)
	tamp = getTime()
	filename = '%s/%s.png' %(path,tamp)
	driver.get_screenshot_as_file(filename)
	print "截图成功"

#获取时间戳
def getTime():
	tamp = time.strftime('%Y-%m-%d-%H-%M-%S',time.localtime(time.time()))
	print tamp
	return tamp

#查找元素，没找到滑动
# def findLocal():
# 	x = 1
# 	while x == 1:
# 		if fact() == 1:
# 			swipeUp(5000)
# 			time.sleep(3)
# 			uploadVideo()
# 			fact()
# 		else:
# 			print "最后一页"
# 			uploadVideo()
# 			x = 2
#
# #递归
# def fact():
# 	n = 1
# 	try:
# 		element = wait1.until(lambda driver: driver.find_elements_by_id('com.video.wallpaper:id/img'))
# 		img_list = driver.find_elements_by_id('com.video.wallpaper:id/img')  # list定位
# 		if len(img_list) < 9:
# 			return n+1
# 		else:
# 			return n
# 	except Exception,e:
# 		print e

#获取video列表
def getVideoList():
	element = wait.until(lambda driver: driver.find_elements_by_id('com.video.wallpaper:id/img'))
	img_list = driver.find_elements_by_id('com.video.wallpaper:id/img')
	return img_list

#上传视频
def uploadVideo(img_list, value):
	# element = wait1.until(lambda driver: driver.find_elements_by_id('com.video.wallpaper:id/img'))
	# img_list = driver.find_elements_by_id('com.video.wallpaper:id/img')  # list定位
	for img in img_list:
		try:
			driver.find_element_by_id('com.video.wallpaper:id/img_close').click() # 关闭审核标准弹框
		except:
			pass
		value = value + 1
		print str(value) + '====================================='
		img.click()
		try:
			# 视频裁剪页
			element = wait1.until(lambda driver: driver.find_element_by_android_uiautomator(
				'new UiSelector().className("android.widget.TextView").text("视频剪切")'))
		except Exception,e:
			print "视频裁剪页-文件无效或不符合要求"
			getScreenShot() #出现错误后截图
			#这个是配置文件的路径
			CONF_LOG = "%s/Config/log.conf" %os.getcwd()
			logging.config.fileConfig(CONF_LOG)
			logger = logging.getLogger()
			#下面就是使用日志打印日志信息
			logger.info("info类型的日志")
			logger.error("error 的日志")
			continue
		else:
			try:
				driver.find_element_by_id('com.video.wallpaper:id/img_done').click()
			except:
				print "视频剪裁页-视频文件异常"
				getScreenShot()  # 出现错误后截图
				driver.back()
				continue

		try:
			# 视频编辑页
			element = wait1.until(lambda driver: driver.find_element_by_id('com.video.wallpaper:id/et_title'))
		except:
			print "视频编辑页-文件异常"
			getScreenShot()  # 出现错误后截图
			driver.back()
			continue
		else:
			try:
				ed_title = driver.find_element_by_id('com.video.wallpaper:id/et_title')
				title = 'test' + str(value)
				ed_title.send_keys(title)
			except Exception, e:
				print "视频编辑页-添加title失败"
				getScreenShot()  # 出现错误后截图
				driver.back()
				driver.find_element_by_id('android:id/button1').click()
				continue
			try:
				ed_tag = driver.find_element_by_id('com.video.wallpaper:id/tv_id').click()
				ed_search = driver.find_element_by_id('com.video.wallpaper:id/et_search')
				ed_search.send_keys('kobe')
				#time.sleep(3)
				img_search = driver.find_element_by_id('com.video.wallpaper:id/img_search').click()
				recycler_search = driver.find_element_by_id('com.video.wallpaper:id/recycler_search')
				tag_search = recycler_search.find_elements_by_class_name('android.widget.RelativeLayout')
				tag_search[0].click()
				driver.back()
			except Exception,e:
				print "视频编辑页-添加tag失败"
				getScreenShot()  # 出现错误后截图
				driver.back()
				time.sleep(3)
				#driver.back()
				driver.find_element_by_id('android:id/button1').click()
				continue
			try:
				element = wait.until(lambda driver: driver.find_element_by_id('com.video.wallpaper:id/btn_video_upload'))
				btn_upload = driver.find_element_by_id('com.video.wallpaper:id/btn_video_upload')
				btn_upload.click()
			except:
				print "视频编辑页-发布按钮不可点"
				getScreenShot()  # 出现错误后截图
				driver.back()
				driver.find_element_by_id('android:id/button1').click()
				continue
			try:
				element = wait.until(lambda driver: driver.find_elements_by_id('com.video.wallpaper:id/img'))
			except Exception, e:
				print "loading时间过长，发布失败"
				getScreenShot()  # 出现错误后截图
				return 0
			else:
				print "上传成功" + str(value)


#启动应用
driver = Connect('Android', '5.0.2', 'Aqua Ace', 'com.videoscreen', 'com.videoscreen.MainActivity')
#driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)
waitFor(5) #强制等待，单位s
wait = WebDriverWait(driver,60)
wait1 = WebDriverWait(driver,10)

#切换到“我的”页面
element = wait.until(lambda driver: driver.find_element_by_android_uiautomator('new UiSelector().className("android.widget.TextView").text("我的")'))
my_tab = driver.find_element_by_android_uiautomator('new UiSelector().className("android.widget.TextView").text("我的")')
my_tab.click()

#微信登录
#wx_login()

#视屏-》我的-》我的作品-》批量上传视频
#element = wait.until(lambda driver: driver.find_element_by_id('com.video.wallpaper:id/user_production_layout'))
element = wait1.until(lambda driver: driver.find_element_by_id('com.video.wallpaper:id/user_production_layout'))
localvideo = driver.find_element_by_id('com.video.wallpaper:id/user_production_layout')
localvideo.click()
#我的作品页
element = wait1.until(lambda driver: driver.find_element_by_id('com.video.wallpaper:id/title_title'))
#上传按钮
element =wait1.until(lambda driver:driver.find_element_by_id('com.video.wallpaper:id/user_production_upload_btn'))
upload_btn = driver.find_element_by_id('com.video.wallpaper:id/user_production_upload_btn').click()
#本地视频页
element = wait1.until(lambda driver: driver.find_element_by_id('com.video.wallpaper:id/title_title'))
element = wait_get_element_by_id(['com.video.wallpaper:id/img'],1.5)

#计算需要滑动次数
num_upload = raw_input("input:") #输入总的视频个数
every_page_num = 9
swipe_num = int(num_upload)/every_page_num

if swipe_num == 0: #小于9个视频时
	value = 0
	video_list = getVideoList()  # 获取所有video列表
	uploadVideo(video_list, value)  # 上传视频
else: #大于等于9个视频时
	for num in range(0, swipe_num):
		#print num
		value = num * 9
		if num != 0:
			swipeUp(5000) #向上滑动
		video_list = getVideoList() #获取所有video列表
		flag = uploadVideo(video_list, value) #上传视频
		if flag == 0:
			print "上传失败，结束测试"
			break

'''
#视屏-》主页tab
element = wait.until(lambda driver: driver.find_element_by_android_uiautomator('new UiSelector().className("android.widget.TextView").text("主页")'))
main_tab = driver.find_element_by_android_uiautomator('new UiSelector().className("android.widget.TextView").text("主页")')
main_tab.click()
#推荐
element = wait.until(lambda driver: driver.find_element_by_android_uiautomator('new UiSelector().className("android.widget.TextView").text("推荐")'))
recomm_tab = driver.find_element_by_android_uiautomator('new UiSelector().className("android.widget.TextView").text("推荐")')
recomm_tab.click()

#向上滑动5次
x = driver.get_window_size()['width']
y = driver.get_window_size()['height']

for i in range(5):
	driver.swipe(x/2, y*6/8, x/2, y*1/8) #由下向上滑动操作
	driver.tap([(300,600)],1000) #单击操作
	element = wait.until(lambda driver: driver.find_element_by_id('com.video.wallpaper:id/wallpaper_detail_download_clickimg'))
	driver.find_element_by_id('com.video.wallpaper:id/wallpaper_detail_download_clickimg').click()
	try:
		element = wait1.until(lambda driver: driver.find_element_by_id('com.video.wallpaper:id/itemview_novoice_dismiss'))
	except:
		print "not first time"
		pass
	else:
		driver.find_element_by_id('com.video.wallpaper:id/itemview_novoice_dismiss').click()
	print i
'''