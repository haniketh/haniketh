#file handling in python :
f=open("data.txt",'r')


#writing lines()
f=open ("data.txt",'w')
f.writelines#(["line\n,line2\n,line3\n"])
f.close



#read lines():
f=open ("data.txt","r")
print(f.readline())#first line
print(lines)
