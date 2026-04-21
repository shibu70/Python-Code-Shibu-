#MARSHEET GENERATOR

name = input("Enter Student Name: ")
roll = input("Enter Roll Number: ")

print("\nEnter marks out of 100:")

math = float(input("Math: "))
science = float(input("Science: "))
english =float(input ("English: "))
computer =float(input("Computer: "))
hindi =float(input("Hindi: "))

# Total & Percentage
total = math + science + english + computer + hindi
percentage = total / 5

# Grade Calculation
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

# Printing Marksheet
print("\n============================= ")
print("        STUDENT MARKSHEET     ")
print("============================= ")
print("Name       :", name)
print("Roll No    :", roll)
print("-----------------------------")
print("Math       :", math)
print("Science    :", science)
print("English    :", english)
print("Computer   :", computer)
print("Hindi      :", hindi)
print("-----------------------------")
print("Total Marks:", total)
print("Percentage :", percentage, "%")
print("Grade      :", grade)
print("=============================")