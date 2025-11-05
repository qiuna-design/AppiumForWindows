# coding:utf-8

import unittest
from utils import videoscreen
from utils.videoscreen import Login
import HTMLTestRunner
import sys

reload(sys)
sys.setdefaultencoding('utf8')

class TestVideoscreen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = videoscreen.connect('Android','5.0.2','Aqua Ace','com.videoscreen','com.videoscreen.MainActivity')
        cls.login = videoscreen.Login(driver=cls.driver)
        cls.wait = videoscreen.wait_driver(cls.driver, 30)
    def tearDownClass(cls):
        cls.driver.quit()

    def test_login_wx(self):
        data = {"name":"kaolaxiaowupo","password":"kaolaxiaowupo123"}
        res = self.login.run_main('weixin', self.wait, data)
        print res

if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(TestVideoscreen('test_login_wx'))

    filename = 'videoscreen_test.html'
    fp = file(filename, 'wb')
    runner = HTMLTestRunner.HTMLTestRunner(
        stream= fp,
        title= 'VideoScreenTest',
        description= 'VideoScreen测试报告'
    )

    runner.run(suite)

    fp.close()