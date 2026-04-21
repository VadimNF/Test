import time
import os

res = ''
for i in range(0,1000):
    time.sleep(0.3)
    res += '|'
    if len(res) == 10:
        res = ''
        os.system('clear' if os.name == 'posix' else 'cls')
    print(res, end='\r')
