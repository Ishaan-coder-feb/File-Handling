file=open("Shopping-list.txt","w")
file.write("1.Banana\n")
file.write("2.Apple\n")
file.write("3.Eggs\n")
file.write("4.Milk\n")
file.write("5.Laban\n")
file.write("6.Biscuits\n")
file.write("7.Wheat\n")
file.write("8.Chocolate\n")
file.close()
file=open("Shopping-list.txt","r")
content=file.read()
print(content)
file.close()
file=open("Shopping-list.txt","a")
file.write("9.Bread\n")
file.write("10.Paneer")
file.close()
file=open("Shopping-list.txt","r")
lines=file.readlines()
print("My shopping list has ",len(lines),"lines")
print("My final shopping list:\n")
for line in lines:
    print(line,end="")
file.close()





