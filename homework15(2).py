# 4. მიმაგრებულ students.csv ფაილიდან წაიკითხეთ ინფორმაცია, გაფილტრეთ Grade-ის მიხედვით შემდეგნაირად:
#    ყველა სტუდენტი, რომელსაც 50-ზე ნაკლები ქულა აქვს შეინახეთ ახალ ფაილში(failed_students.csv)
#    ყველა სტუდენტი, რომელსაც 50-ზე მეტი ქულა აქვს შეინახეთ ახალ ფაილში(passed_students.csv)

#    ფაილებიდან ინფორმაციის წასაკითხად და ჩასაწერად აუცილებლად გამოიყენეთ DictReader და DictWriter!

import csv

with (
    open("students.csv", "r") as file,
    open("failed_students.csv", "w") as failed,
    open("passed_students.csv", "w") as passed
):
    reader = csv.DictReader(file)

    header = ["ID", "First Name", "Last Name", "Grade"]

    failed = csv.DictWriter(failed, fieldnames=header)
    passed = csv.DictWriter(passed, fieldnames=header)

    failed.writeheader()
    passed.writeheader()

    for student in reader:
        grade = int(student["Grade"])

        if grade < 50:
            failed.writerow(student)
        elif grade > 50:
            passed.writerow(student)

