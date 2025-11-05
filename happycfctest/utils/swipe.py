#coding=utf-8

import time

class AllSwipe():

    def __init__(self, driver):
        self.driver = driver

    # 获取屏幕大小
    def getSize(self):
        x = self.driver.get_window_size()['width']
        y = self.driver.get_window_size()['height']
        return (x, y)

    # 向左滑动
    def swipeLeft(self, t):
        l = self.getSize()
        x1 = int(l[0] * 0.9)
        y1 = int(l[1] * 0.5)
        x2 = int(l[0] * 0.1)
        self.driver.swipe(x1, y1, x2, y1, t)

    # 向右滑动
    def swipeRight(self, t):
        l = self.getSize()
        x1 = int(l[0] * 0.25)
        y1 = int(l[1] * 0.5)
        x2 = int(l[0] * 0.95)
        self.driver.swipe(x1, y1, x2, y1, t)

    # 向上滑动
    def swipeUp(self, t):
        l = self.getSize()
        x1 = int(l[0] * 0.5)
        y1 = int(l[1] * 0.9)
        y2 = int(l[1] * 0.01)
        self.driver.swipe(x1, y1, x1, y2, t)
        time.sleep(5)

    # 向下滑动
    def swipeDown(self, t):
        l = self.getSize()
        x1 = int(l[0] * 0.5)
        y1 = int(l[1] * 0.25)
        y2 = int(l[1] * 0.75)
        self.driver.swipe(x1, y1, x1, y2, t)

    # 查找元素，没找到滑动
    def findLocal(self,num,id):
        x = 1
        while x == 1:
            if self.fact(id) == 1:
                if num == 'up':
                    self.swipeUp(2000)
                elif num == 'down':
                    self.swipeDown(2000)
                elif num == 'left':
                    self.swipeLeft(2000)
                elif num == 'right':
                    self.swipeRight(2000)
                time.sleep(3)
                self.fact(id)
            else:
                print ("找到了")
                x = 2
                return True

    # 递归
    def fact(self,id):
        n = 1
        try:
            self.driver.find_element_by_id('%s').click() % id
        except Exception, e:
            return n