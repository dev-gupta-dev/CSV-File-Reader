import csv
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Marks"])
    writer.writerow(["Dev", 85])
    writer.writerow(["Aman", 92])
    writer.writerow(["Riya", 78])
    writer.writerow(["Sam", 90])

def read_csv(filename):
    students = []
    with open(filename, "r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        for row in reader:
            students.append((row[0], int(row[1])))  # (name, marks)
    return students

def analyze_students(students):
    total = sum(marks for _, marks in students)
    avg = total / len(students)
    topper = max(students, key=lambda x: x[1])  # highest marks
    return avg, topper

students = read_csv("students.csv")
print("📊 Student Records:", students)

avg, topper = analyze_students(students)
print(f"Average Marks: {avg}")
print(f"Topper: {topper[0]} with {topper[1]} marks")
