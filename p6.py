# Base Class: Person
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


# Department Class (to be aggregated)
class Department:
    def __init__(self, name, intake):
        self.name = name
        self.intake = intake
        self.admitted_students = []

    def allocate_student(self, student):
        if len(self.admitted_students) < self.intake:
            self.admitted_students.append(student)
            return f"Student {student.name} allocated to {self.name}."
        else:
            return f"No seats available in {self.name}."


# AdmissionForm Class (Encapsulation)
class AdmissionForm:
    def __init__(self, student, documents):
        self.student = student
        self.__documents = documents  # private attribute

    def verify_documents(self):
        required_docs = ["ID Proof", "Marksheet", "Photo"]
        missing = [doc for doc in required_docs if doc not in self.__documents]
        if missing:
            return f"Missing documents: {', '.join(missing)}"
        return "All documents verified."


# Student Class (inherits Person, aggregates Department)
class Student(Person):
    def __init__(self, name, age, form, department: Department):
        super().__init__(name, age)  # using super()
        self.form = form
        self.department = department
        self.admitted = False

    def apply_for_admission(self):
        verification = self.form.verify_documents()
        if "Missing" in verification:
            return verification
        allocation_status = self.department.allocate_student(self)
        if "allocated" in allocation_status:
            self.admitted = True
        return allocation_status
