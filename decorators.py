def decorators(funct):
    def simple():
        print("Nayana")
        funct()
        print("abhi")
    return simple

@decorators
def name():
    print("sinchana")

name()