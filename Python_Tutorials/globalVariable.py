x = "awesome"
y = "awsome"
def myfuc():
    global x
    x = "super"
    y = "good"
    print(x,y)

print("after calling function: ")
myfuc()
print("printing outside function: ",x,y)