#Defing the list "attendance".
attendance = ["Present", "Absent", "Present","Present", "Absent", "Present"]

#Display the list with enumerated students.
for i in range(len(attendance)):
  print("Student", i + 1,":", attendance[i])
  
print(" ")

#Count the number of present students
attendance.count("Present")

#Count the number of absent students.
attendance.count("Absent")

#Determine the number of total students.
len(attendance)

#Display attendance summary.
print("Attendance Summary")
print("-"*20)

print("Total number of students:",len(attendance))
print("Present students:",attendance.count("Present"))
print("Absent students:",attendance.count("Absent"))
