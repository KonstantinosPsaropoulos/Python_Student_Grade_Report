student_name = input("Ονοματεπώνυμο: ")
grades = []

while True:
    first_grade = float(input("Πρώτος βαθμός: "))
    if 0 <= first_grade <=20:
        grades.append(first_grade)
        break
    else:
        print("Μη έγκυρος βαθμός (0 - 20). Δοκιμάστε ξανά.")

while True:
    second_grade = float(input("Δεύτερος βαθμός: "))
    if 0 <= second_grade <=20:
        grades.append(second_grade)
        break
    else:
        print("Μη έγκυρος βαθμός (0 - 20). Δοκιμάστε ξανά.")

while True:
    third_grade = float(input("Τρίτος βαθμός: "))
    if 0 <= third_grade <=20:
        grades.append(third_grade)
        break
    else:
        print("Μη έγκυρος βαθμός (0 - 20). Δοκιμάστε ξανά.")

while True:
    fourth_grade = float(input("Τέταρτος βαθμός: "))
    if 0 <= fourth_grade <=20:
        grades.append(fourth_grade)
        break
    else:
        print("Μη έγκυρος βαθμός (0 - 20). Δοκιμάστε ξανά.")

average = sum(grades)/len(grades)
highest_grade = max(grades)
lowest_grade = min(grades)

if average >= 18:
    result = "Άριστα"
elif average >= 10:
    result = "Επιτυχία"
else:
    result = "Χρειάζεται επανάληψη"

print("----- Κάρτα Εκπαιδευόμενου -----")
print(f"Εκπαιδευόμενος/η: {student_name}")
print(f"Βαθμοί: {grades}")
print(f"Μέσος όρος: {average:.2f}")
print(f"Μεγαλύτερος βαθμός: {highest_grade}")
print(f"Μικρότερος βαθμός: {lowest_grade}")
print(f"Αποτέλεσμα: {result}")
print("-------------------------------")