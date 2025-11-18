class Man:
    def __init__(self, name):
        self.name=name
        print("Initialized!")

    def hello(self):
        print("Hello " + self.name + "!")
    def goodbye(self):
        print("Goodby " + self.name + "!")

m = Man("Shunichi")
m.hello()
m.goodbye()
