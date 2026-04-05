
ammount =int(input("please enter ammount for withdraw:"))
note1=ammount//100
note2=(ammount%100)//50
note3=((ammount%100)%50)//10
print("notes of 100 rupee",note1)
print("notes of 50 rupee",note2)
print("notes of 10 rupee",note3)