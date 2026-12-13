class MyClass: 
    def __or__(self, other):
        print("or 호출")
        return other

a = MyClass()
a | 100