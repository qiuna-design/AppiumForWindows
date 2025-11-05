# coding:utf-8

import unittest
from myhttp import RunMethod
import HTMLTestRunner
import sys

reload(sys)
sys.setdefaultencoding('utf8')

class TestDemo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.run_method = RunMethod()
    def test_get(self):
        data = {}
        res = self.run_method.run_main('Get', 'http://www.baidu.com', data)
        print res
    def test_post(self):
        data = {"username":"185xxxxx","password":"111111","verify":"", "referer":"http://m.imooc.com"}
        res = self.run_method.run_main('Post', 'http://m.imooc.com/passport/user/login', data)
        print res

if __name__ == '__main__':
    suite = unittest.TestSuite()
    suite.addTest(TestDemo('test_get'))
    suite.addTest(TestDemo('test_post'))
    #定义报告路径
    filename = 'myhttp_test.html'
    #定义报告文件权限，wb，表示有读写权限
    fp = file(filename, 'wb')
    runner = HTMLTestRunner.HTMLTestRunner(
        stream= fp,
        title= 'HttpTest',
        description = 'Http测试报告'
    )
    #unittest.TextTestRunner.run(suite)
    #执行测试用例集
    runner.run(suite)
    #关闭文件，否则会无法生成文件
    fp.close()
