#coding=utf-8
"""
获取设备基本信息
"""
import os
import time
import subprocess

dev_list = []

#获取所有连接的手机序列号
def get_devices():
    #返回 device model 和 device id
    cmd1 = 'D:\\android-sdk-windows\\platform-tools\\adb.exe devices '
    rt = os.popen(cmd1).readlines()  # os.popen()执行系统命令并返回执行后的结果
    n = len(rt) - 2
    print("当前已连接待测手机数为：" + str(n))
    for i in range(n):
        nPos = rt[i + 1].index("\t")
        dev = rt[i + 1][:nPos]
        #phone_model = os.popen("adb -s " + dev + ' shell cat /system/build.prop | find "ro.product.model="').readlines()  # 获取手机型号
        #dev_model = phone_model[0][17:].strip('\r\n')
        #dev_model_list.append(dev_model)
        dev_list.append(dev)
        print(dev_list)
        #device_dict.update({dev:dev_model})
    return dev_list

def get_logcat(threadName):
    day = time.strftime("%Y-%m-%d", time.localtime(time.time()))
    fq = "..\\logs\\logcat\\" + day
    # fq =os.getcwd()[:-4] +'screenShots\\'+day    根据获取的路径，然后截取路径保存到自己想存放的目录下
    tm = time.strftime("%Y-%m-%d_%H_%M_%S", time.localtime(time.time()))
    type = '.txt'
    filename = ""
    if os.path.exists(fq):
        filename = fq + "\\" + tm + "_" + type
    else:
        os.makedirs(fq)
        filename = fq + "\\" + tm + "_" + type

    cmd1 = 'D:\\android-sdk-windows\\platform-tools\\adb.exe shell logcat -v time > %s' %filename
    #rt = os.popen(cmd1)
    subprocess.Popen(cmd1, shell=True)
    print "%s: %s" % (threadName, time.ctime(time.time()))
