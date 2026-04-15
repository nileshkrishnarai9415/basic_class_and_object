
def debug(func):
    def wrapper(*args, **kwargs):
        args_valuse = ', '.join(str(args)for arg in args)
        kwargs_value = ', '.join(f"{k}={v}"for k, v in kwargs.items())
        print(f"calling:{func.__name__} with arg {args_valuse} and kwargs {kwargs_value}")
        return func(*args, **kwargs)
    return wrapper
@debug
def hello():
    print("Hello")


@debug

def greet(name, greeting="Hello"):
    print(f"{greeting},{name}")
greet("chai", greeting="hanji ")