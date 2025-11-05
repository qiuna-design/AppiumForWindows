#coding=utf-8
import HTMLTestRunner
from testcase.Test_LoginPage import Test_Login #登录用例
from utils.BaseMonitor import get_devices
from utils.BaseMonitor import get_logcat
import threading
import unittest
import time
import sys
import os

reload(sys)
sys.setdefaultencoding('utf8')

# 构建测试
suite = unittest.TestSuite()
# 添加需要测试的用例集（测试用例类）
# 登录用例
suite.addTest(unittest.makeSuite(Test_Login))

def report():

    # 定义报告路径
    now = time.strftime("%Y-%m-%d-%H_%M_%S", time.localtime(time.time()))
    path = 'D:\\python_workspace\\AppiumForWindows\\happycfctest\\logs\\'
    if not os.path.isdir(path):
        os.mkdir(path)
    report_abspath = os.path.join(path, now + '_report.html')
    # 定义报告文件权限，wb，表示有读写权限
    fp = file(report_abspath, 'wb')
    # html测试报告插件
    runner = HTMLTestRunner.HTMLTestRunner(
        stream=fp,
        title='幸福花app-登录测试报告',
        description='幸福花app-登录测试报告'
    )
    # runner = unittest.TextTestRunner()#文本类测试报告，输出在命令窗口
    # 执行测试
    runner.run(suite)
    # 关闭文件，否则会无法生成文件
    fp.close()

#多线程启动
class MonkeyThread(threading.Thread):
    def __init__(self, dev):
        threading.Thread.__init__(self)
        self.thread_stop = False
        self.dev = dev
    def run(self):
        time.sleep(2)
        start(self.dev)

def create_threads_monkey(device_list):
    thread_instances = []
    if device_list != []:
        for id_device in device_list:
            dev = id_device
            instance = MonkeyThread(dev)
            thread_instances.append(instance)
        for instance in thread_instances:
            instance.start()

def start(dev):
    print("--------------开始执行测试用例集----------------")
    test = runTest()
    test.run(self.config, self.device)
    report()

    # logcat日志
    logcat_log = path_log + "\\" + run_time + "logcat.log"
    cmd_logcat = "adb -s " + dev + " logcat > %s" % (logcat_log)
    os.popen(cmd_logcat)
    # print("logcat 命令:", cmd_logcat)



#执行测试，只有执行该文件的时候才执行测试
if __name__ =='__main__':
    device_list = get_devices()
    create_threads_monkey(device_list)