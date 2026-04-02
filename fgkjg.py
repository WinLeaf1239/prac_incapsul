import datetime
import os


def func1():
    print(func1.__name__)

def func2():
    print(func2.__name__)

def func3():
    print(func3.__name__)

def func4():
    print(func4.__name__)


def logger(func):
    def wrapper(*args):
        print(f'{os.getlogin()}-{datetime.datetime.now()}-{func.__name__}-start')
        result = func(*args)
        file = open('logs.txt' , 'w' , encoding='UTF-8')
        print(f'{os.getlogin()}-{datetime.datetime.now()}-{func.__name__}-ok')
        return result #чтобы переменная была до принта
    return wrapper

#logger(func1)
@logger
def glue(*args):
    res = ''
    for i in args:
        res += i
    return res

print(glue('jjj' , 'kkkkk'))

