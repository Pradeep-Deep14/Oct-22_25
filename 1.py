class Test:
    def __init__(self,x):
        self.x=x
        x=20
obj= Test(10)
print(obj.x)

# Output: 10
# Explanation: In the __init__ method, self.x is assigned the value of the parameter x, which is 10.
# The line x=20 only changes the local variable x within the __init__ method and does not affect self.x.
