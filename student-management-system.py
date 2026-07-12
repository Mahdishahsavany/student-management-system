dict1={"0001":["mahdi",20],"0002":["ali",18],"0003":["raha",19],"0004":["sara",20]}
while True:
       print(" name and score => 1\n","enter new student => 2\n","remove student => 3\n","replace score => 4\n","prezent and present students => 5\n","max score => 6\n","average score => 7\n","search students and view score with name => 8\n","search students and view score with code => 9")
       menu=input("enter the menu:").lower()
       if menu=="1":
              print(dict1.values())
       if menu=="2":
              code=input("enter student code:")    
              name=input("enter name student:")
              score=int(input("enter student score:"))
              dict1[code]=[name,score]
              print(f"dict1:{dict1}")
       if menu=="3":
           remove=input("enter the student code for remove:")
           if remove in dict1:
                  dict1.pop(remove)
                  print(f"dict1:{dict1}")
           else:
                  print("student code not found.")
       if menu=="4":
             code=input("enter student  code:")
             if code in dict1:
                    new_score=input("enter new score:")
                    del dict1[code][1]
                    dict1[code].insert(1,int(new_score))
                    print(f"dict1:{dict1}")
             else:
                     print("student code not found.")
       if menu=="5":
              all_students=set()
              for i in dict1.keys():
                     str1=dict1[i][0]
                     all_students.add(str1)
              present=set(input("enter the present students:").split())
              absent=all_students.difference(present)
              print(f"all students:{all_students}\npresent:{present}\nabsent:{absent}")
       if menu=="6":
             max_score = max(student[1] for student in dict1.values())
             top_students = [student[0] for student in dict1.values() if student[1] == max_score]
             print(f"max score: {max_score}")
             print(f"top students: {', '.join(top_students)}")
       if menu=="7":
              total_score=0
              number=0
              for student in dict1.values():
                      total_score+=student[1]
                      number+=1
              print(f"average score:{total_score/number}")
       if menu=="8":
              search=input("enter the name student:")
              a=[i[1] for i in dict1.values() if i[0]==search]
              print(f"score:{a}")
       if menu=="9":
            try:
                search=input("enter the student code:")
                print(f"score:{dict1[search][1]}")
            except:
                   print("student code not found.")