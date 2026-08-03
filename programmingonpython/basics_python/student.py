# afile=open("/workspaces/kalli.com/basics_python/remo.txt","r")
# file=afile.read().lower()
# print("context of the text file as ",file)
# spli =file.split()
# dic = {}
# for word in file:
#     if spli in dic:
#         dic[word]+=1
#     else:
#         dic[word]=1
# sort=sorted(dic.items(), key=lambda x:x[1],reverse=True)
# print("the 10 frequent words of context are the ")
# for word,count in sort:
#     print(word,":",count)
# afile.close()
# afile = open("/workspaces/kalli.com/basics_python/remo.txt", "r")

# text = afile.read().lower()

# print("context of the text file is:", text)

# spli = text.split()

# dic = {}

# for word in spli:
#     if word in dic:
#         dic[word] += 1
#     else:
#         dic[word] = 1

# sort = sorted(dic.items(), key=lambda x: x[1], reverse=True)

# print("The 10 most frequent words are:")

# for word, count in sort[:10]:
#     print(word, ":", count)

# afile.close()
# import math
# n= int(input("enter terms of list:"))
# list=[]
# for k in range(n):
#     num=float(input("enter values of lists :"))
#     list.append(num)
# mean=sum(list)/n
# vari=sum((x-mean)**2 for x in list)/n
# st=math.sqrt(vari)
# print(mean)
# print(vari)
# print(st)

# file =open("raju.txt","r")
# text = file.read().lower()
# print("context of file is ",text)
# words = text.split()
# fre={}
# for word in words:
#     if word in fre:
#         fre[word]+=1
#     else:
#         fre[word]=1
# sor=sorted(fre.items(),key=lambda x:x[1],reverse=True)
# print("the to 10 frequent words are the :")
# for word , count in sor[:10]:
#     print(word,":",count)
# file.close()
names=[]
all_marks=[]
n = int(input("enter number of students :"))
for s in range(n):
    print("student detailes:",{s+1})
    name=input("enter student name:")
    names.append(name)
    marks=[]
    print("enter 6 subjects marks :")
    for i in range(6):
        mark =input("enter 6 subjects marks {i+1}")
        marks.append(mark)

    for i in range(6):
        for j in range(5-i):
            if marks[j]<marks[j + 1]:
                temp=marks[j]
                marks[j]=marks[j + 1]
                marks[j + 1]=temp
    all_marks.append(marks)

for i in range(n):
    print("the student name ",name[i])
    print("the marks in desending order ",all_marks[i])