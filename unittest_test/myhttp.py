# coding:utf-8
import requests
import json

class RunMethod:

    #post接口主入口
    def post_main(self, url, data):
        # 参数必须按照url、data、header顺序传入
        res1 = requests.post(url=url, data=data)
        res = res1.json()
        return res

    #get接口主入口
    def get_main(self, url, data):
        #res = requests.get(url=url, data=data).json()
        res = requests.get(url=url, data=data)
        return res

    #接口调用主函数
    def run_main(self, method, url=None, data=None):
        res = None
        if method == 'Post':
            res = self.post_main(url, data)
        else:
            res = self.get_main(url, data)
        return res

if __name__ == '__main__':
    data = {}
    t = RunMethod()
    print t.run_main('Get', 'http://www.baidu.com')