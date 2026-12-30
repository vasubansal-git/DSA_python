# Recursion using parameters (print x N times)

def func(x, n):
    if n == 0:
        return
    print(x)
    func(x, n - 1)

func(15, 4)

# print 1 to n using recursion.[Head recursion]

def func(i, n):
    if i > n:
        return
    print(i)
    func(i + 1, n)

func(1, 4)

# print N to 1 using recursion. [Tail recursion]

def func(i, n):
    if i > n:
        return 
    func(i + 1, n)
    print(i)

func(1, 5)

# print N to 1 using recursion. [Head recursion]

def func(n):
    if n == 0:
        return
    print(n)
    func(n - 1)

func(4)

# print 1 to N using recursion. [Tail recursion]

def func(n):
    if n == 0:
        return
    func(n - 1)
    print(n)

func(4)