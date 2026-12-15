class foo:
    def __init__(self, x= None):
        self.__x = x
    
    @property
    def x(self):
        return self.__x or 0

    @x.setter
    def x(self, value):
        if value < 0:
            raise ValueError("x must be non-negative")
        self.__x += value

    @x.deleter
    def x(self):
        self.__x = 0

foo = foo(10)
print(foo.x)  # Output: 10
foo.x = 5
del foo.x
foo.x = 3 
print(foo.x)  # Output: 5
