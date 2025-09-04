print('this is the second file i have written something')

def fib(n):
    if n <=2:
        return n
    result = fib(n-1) + fib(n-2)
    print(result)
    return result
print(fib(5))

while True:
    print('hello world')
    break
print('hello')