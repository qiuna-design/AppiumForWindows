# -*- coding:utf-8 -*-

import unittest
import mystudent_test
import HTMLTestRunner

import sys
reload(sys)
sys.setdefaultencoding('utf8')

suite = unittest.TestSuite()

suite.addTest(unittest.makeSuite(mystudent_test.TestStudent))

filename = 'test.html'
fp = file(filename, 'wb')
runner = HTMLTestRunner.HTMLTestRunner(
    stream = fp,
    title = 'appiumTest',
    description= '测试报告')
runner.run(suite)

fp.close()