import threading
from BusServoControl import *
import action_group_controller as controller

def getServoPulse(id):
    return getBusServoPulse(id)

def getServoDeviation(id):
    return getBusServoDeviation(id)

def setServoPulse(id, pulse, use_time):
    setBusServoPulse(id, pulse, use_time)

def setServoDeviation(id ,dev):
    setBusServoDeviation(id, dev)
    
def saveServoDeviation(id):
    saveBusServoDeviation(id)

def unloadServo(id):
    unloadBusServo(id)

def runActionGroup(num):
    threading.Thread(target=controller.runAction, args=(num, )).start()    

def stopActionGroup():    
    controller.stop_action_group()  
