from utils import clear_console

students: dict[str, float] = {}

def title(userMsg = '', subtitle = ""):
  clear_console()
  if userMsg: print(userMsg)
  print("-" * 32,
        ("-" * 7) + " STUDENT DATABASE " + ("-" * 7),
        sep="\n")
  if subtitle:
    pad = "-" * int((32 - (len(subtitle) + 2)) / 2)
    print(pad + " " + subtitle + " " + pad)
  print("-" * 32)
  
def prompt(text: str = "Select Option: "):
  print("-" * 32)
  userInput = input(text)
  return userInput

def findStudent() -> str | None:
  student: str | None = None
  while not student:
    print(("-" * 9) + " FIND STUDENT " + ("-" * 9))
    nameInput = prompt("Enter Student Name (x to cancel): ")
    if nameInput.lower() == "x": return None
    if nameInput in students: student = nameInput
    else: print("Student not found. Try again.")
  return student

def mainMenu(userMsg = ''):
  title(userMsg, "MAIN  MENU")
  print("1) New Student")
  print("2) Edit Student")
  print("3) Delete Student")
  print("4) View Students")
  print("5) Exit Database")

def newStudent(userMsg = '') -> str:
  title(userMsg, "NEW  STUDENT")
  name = ""
  while not name:
    userInput = input("Name: ")
    if len(userInput) > 2 and len(userInput) <= 100:
      name = userInput
    else:
      print("Invalid Name. Must be 3-100 characters. Try Again.")
  grade: float = -1
  while grade < 0 or grade > 100:
    userInput = input("Grade: ")
    inputNum = float(userInput)
    if inputNum >= 0 and float(userInput) <= 100:
      grade = float(userInput)
    else:
      print("Invalid Grade. Must be a number 0-100. Try Again.")
  students[name] = grade
  return "Student Added Successfully!"

def editStudent(userMsg = '', student: str | None = None) -> str:
  title(userMsg, "EDIT STUDENT")
  currentStudent: str | None = student
  if not currentStudent: currentStudent = findStudent()
  while currentStudent:
    title(userMsg, "EDIT STUDENT")
    print(f"1) Name: {currentStudent}",
          f"2) Grade: {students[currentStudent]}",
          "3) Finish Editing", sep="\n")
    editInput: str = prompt()
    match editInput:
      case "1":
        nameInput: str = prompt("Enter a new name (x to cancel): ")
        if nameInput == nameInput.lower() == "x": continue
        if len(nameInput) > 2 and len(nameInput) <= 100:
          students[nameInput] = students[currentStudent]
          del students[currentStudent]
          currentStudent = nameInput
          userMsg = "Student Name Updated!"
        else: userMsg = "Invalid Name. Must be 3-100 characters. Try again."
      case "2":
        gradeInput: str = prompt("Enter a new grade (x to cancel): ")
        if gradeInput.lower() == 'x': continue
        gradeNum = float(gradeInput)
        if gradeNum >= 0 and gradeNum <= 100:
          students[currentStudent] = gradeNum
          userMsg = "Student Grade Updated!"
        else: userMsg = "Invalid Grade. Must be 0-100. Try again."
      case "3":
        currentStudent = None
      case _:
        print("Invalid Option. Try again.")
  return ""

def deleteStudent(userMsg = "") -> str:
  title(userMsg, "DELETE  STUDENT")
  student: str | None = findStudent()
  if student:
    confirm = prompt(f"Confirm DELETE Student {student}? Y/N: ")
    if confirm.upper() == "Y":
      del students[student]
      return "Student Deleted Successfully!"
    else: return "Student Deletion Cancelled."
  return "No Student Found"


def viewStudents(userMsg = "") -> str:
  view = True
  while view:
    title(userMsg, "VIEW  STUDENTS")
    print("Name: Grade",
          "-" * 32, sep="\n")
    for student, grade in students.items():
      print(f"{student}: {grade}%")
    userInput = prompt("Enter Name to Edit (x to exit): ")
    if userInput.lower() == 'x': view = False
    elif userInput in students: userMsg = editStudent("", userInput)
    else: userMsg = "Student not found. Try again."
  return ""

running = True
userMsg = ""
while running:
  mainMenu(userMsg)
  userMsg = ""
  userInput = prompt()
  match userInput:
    case "1":
      userMsg = newStudent()
    case "2":
      userMsg = editStudent()
    case "3":
      userMsg = deleteStudent()
    case "4":
      userMsg = viewStudents()
    case "5":
      running = False
    case _:
      userMsg = "Invalid selection. Try again."
else:
  print("Thank you for using STUDENT DATABASE. Have a great day!")