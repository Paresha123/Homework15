# 3. დაწერეთ ფუნქცია, რომელიც ატრიბუტად მიიღებს რიცხვს, რა რიცხვსაც გადავცემთ, იმდენჯერ შეეკითხება მომხმარებელს 
#    სახელს, გვარს და ასაკს. ანუ თუ გადავეცით 3, 3-ჯერ შეეკითხება მომხმარებელს აღნიშნულ ინფორმაციას, ინფუთის 
#    საფუძველზე csv ფაილში ჩაწერეთ შესაბამისი ინფორმაცია შემდეგი სახით, მაგალითად:

#    ID,first_name,last_name,age
#    1,John,Doe,25
#    2,Alice,White,30

#    და ა.შ.
   
#    გამოიყენეთ try, ecxept იმისათვის რომ მომხმარებელმა ასაკის შემოყვანის დროს აუცილებლად ინტეჯერი შემოიყვანოს!
#    ფაილში ჩასაწერად აუცილებლად გამოიყენეთ csv მოდულიდან DictWriter!


import csv

def user(counter):
    with open("list.csv", "w", ) as file:
        header = ["ID", "name", "surname", "age"]
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writeheader()

        for i in range(1, counter + 1):
            name = input("Enter your  name: ")
            surname = input("Enter your surname: ")

            while True:
                try:
                    age = int(input("Enter your age: "))
                    break
                except ValueError:
                    print("Enter the int")

            writer.writerow({
                "ID": i,
                "name": name,
                "surname": surname,
                "age": age
            })
user(3)