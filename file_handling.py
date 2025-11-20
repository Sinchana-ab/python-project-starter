f = open("example.txt", "w")
f.write("hello python family")
f.close()

f1 = open("example.txt","r")
content = f1.read()
print(content)
f.close()

f3 =  open("example.txt","w")
f3.write("\n new content is added")

f3.close()
#content overided

# f3 = open("example.txt", "r")
# cont = f3.read()
# print(cont)

with open("example.txt","a") as d:
    d.write("\n new line is added")
f3 = open("example.txt", "r")
cont = f3.read()
print(cont)
