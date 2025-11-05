20190119
封装驱动函数,driver.py
使用unittest单元测试框架
使用htmlTestRunner生成html测试报告,runner.py
封装python自带的日志，TestLog.py
20190128
封装basepage，元素定位等基本操作
20190201
实现pageobject模式登录、登出测试
20190218
在BasePage中封装截图函数take_screenShot
20190225
ddt、excel数据驱动实现多账户的登录、登出（但是密码输入写死了123asd）
20190301
appium和adb命令同时执行，需要用同一目录的adb，D:\\android-sdk-windows\\platform-tools\\adb.exe
密码根据传参输入


计划：
1、连接多设备
2、自启动appium
3、Android7.0以上适配
4、截图封装---完成
5、数据驱动测试（配置文件）--完成
6、monkey测试集成
7、手势密码
8、密码根据参数输入，现在写死--完成
9、日志重复输出
10、appium和adb命令同时执行--解决


遇见的问题：
1、vivo手机appium click不起作用
开发者选项中，开启usb模拟点击
2、Android7.0以上手机定位不到元素
self.desired_caps['automationName'] = "uiautomator2"
3、每次执行用例，app都重新安装
self.desired_caps['noReset'] = True # 不需要每次都安装apk
4、html报告乱码问题---已解决
5、下载opencv
https://sourceforge.net/projects/opencvlibrary/files/opencv-win/3.1.0/opencv-3.1.0.exe/download
6、数据驱动
1、unpack指数据有多个参数；2、使用数据驱动的方式，用testRunner运行的时候，就只能以类为单位运行，不能直接运行单独的某个测试用例


