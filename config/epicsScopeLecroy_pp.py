"""Pypet definition for LeCroy epicsScope 'LScope'"""
import epicsScope_pp as module

def PyPage(**_):
    return  module.PyPage(instance='LScope:', title='Tektronix MSOx6',
        channels=4)

