import time 

def cache(func):
    chche_valuse = {}
    print(chche_valuse)
    def wrapper(*args):
        if args in chche_valuse:
            return chche_valuse[args]
        result = func(*args)
        
        return result
    return wrapper

@cache
def log_running_function(a, b):
    time.sleep(4)
    return a + b


print(log_running_function(2, 3))
print(log_running_function(2, 3))
print(log_running_function(4, 3))
