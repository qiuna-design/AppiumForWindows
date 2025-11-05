#coding:utf-8
import json

import unittest

class PasswordTestCase(unittest.TestCase):

    '''
    def setUp(self):
        print 'set up'
        file_r = open(self.file).read()
        self.test_data = json.loads(file_r)

        self.test_data = [dict(name='jack',password='Iloverose'),
                          dict(name='rose',password='Ilovejack'),
                          dict(name='tom',password='password123'),
                          dict(name='jerry',password='password')
                          ]

    '''
    @classmethod
    def setUpClass(cls):

        file = './user_data.json'
        print 'before all test methods'
        with open(file) as f:
            cls.test_data = json.loads(f.read())

    def test_week_password(self):
        for data in self.test_data:
            passwd = data['password']

            self.assertTrue(len(passwd)>6)
            #self.assertTrue(passwd != 'password123')

            msg = 'user %s has a weak password' %(data['name'])
            self.assertTrue(passwd != 'password',msg)
            self.assertTrue(passwd != 'password123',msg)

    def test_dummy(self):
        pass

if __name__ =='__main__':
    unittest.main()
