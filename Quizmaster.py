n=input("enter your name:")
sc=0
print("welcome to quizmaster",n)
print("\nyour first question")
print("\n1. What is the hardest natural substance on Earth?\nA)Quartz  B)Diamond  C)Iron  D)Graphite")
a1=input("enter your option:")
if a1.lower()=="b":
    sc+=1
    print("correct")
else:
    print("wrong")
print("\n2. Which is the largest planet in our solar system?\nA)Earth  B)Mars  C)Jupiter  D)Saturn")
a2=input("enter your option:")
if a2.lower()=="c":
    sc+=1
    print("correct")
else:
    print("wrong")
print("\n3. At which place on Earth are days and nights of equal length always?\nA)The Poles  B)The Equator  C)The Prime Meridian  D)The Tropic of Cancer")
a3=input("enter your option:")
if a3.lower()=="b":
    sc+=1
    print("correct")
else:
    print("wrong")
print("\n4. Which metal is liquid at room temperature?\nA)Mercury  B)Silver  C)Lead  D)Gold")
a4=input("enter your option:")
if a4.lower()=="a":
    sc+=1
    print("correct")
else:
    print("wrong")
print("\n5. Which country gifted the Statue of Liberty to the United States?\nA)United Kingdom  B)Canada  C)France  D)Germany")
a5=input("enter your option:")
if a5.lower()=="c":
    sc+=1
    print("correct")
else:
    print("wrong")
print("\n6. Who was the first Prime Minister of India?\nA)Mahatma Gandhi  B)Subhash Chandra Bose  C)Sardar Vallabhbhai Patel  D)Jawaharlal Nehru")
a6=input("enter your option:")
if a6.lower()=="d":
    sc+=1
    print("correct")
else:
    print("wrong")
print("\n7. Which bird is known as a universal symbol of peace?\nA)Eagle  B)Owl  C)Dove  D)Parrot")
a7=input("enter your option:")
if a7.lower()=="c":
    sc+=1
    print("correct")
else:
    print("wrong")
print("\n8.Which is the largest and deepest ocean on Earth?\nA)Atlantic Ocean  B)Indian Ocean  C)Arctic Ocean  D)Pacific Ocean")
a8=input("enter your option:")
if a8.lower()=="d":
    sc+=1
    print("correct")
else:
    print("wrong")
print("\n9.Which gas is most abundant in the Earth's atmosphere?\nA)Oxygen  B)Hydrogen  C)Nitrogen  D)Carbon Dioxide")
a9=input("enter your option:")
if a9.lower()=="c":
    sc+=1
    print("correct")
else:
    print("wrong")
print("\n10.The Olympic Games are normally held every how many years?\nA)2 years  B)4 years  C)5 years  D)6 years")
a10=input("enter your option:")
if a10.lower()=="b":
    sc+=1
    print("correct")
else:
    print("wrong")
print("\nyour score:",sc)
if sc<=4:
    print("you need to improve")
elif sc<=7:
    print("Good")
else:
    print("excellent")

