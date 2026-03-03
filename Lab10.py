#Lab 10, Jack Young, 4/18/2025

class Student:
    def __init__(self, student_id=0, gpa=0, name="none", address="none"):
        self.set_id(student_id)
        self.set_gpa(gpa)
        self.__name = name
        self.__address = address
    
    # Setter methods
    def set_id(self, id_in):
        if id_in < 0 or id_in > 99999:
            raise ValueError('Error: Invalid ID Number')
        self.__student_id = id_in

    def set_gpa(self, gpa_in):
        if gpa_in < 0 or gpa_in > 4:
            raise ValueError('Error: Invalid GPA')
        self.__gpa = gpa_in

    def set_name(self, name):
        self.__name = name

    def set_address(self, address):
        self.__address = address

    # Getter methods
    def get_id(self):
        return self.__student_id

    def get_gpa(self):
        return self.__gpa

    def get_name(self):
        return self.__name

    def get_address(self):
        return self.__address

    # Print method
    def print_info(self):
        print(f"ID: {self.__student_id}")
        print(f"GPA: {self.__gpa}")
        print(f"Name: {self.__name}")
        print(f"Address: {self.__address}")
        
    def read(self):
        read_gpa = float(input('Enter your GPA:'))
        self.set_gpa(read_gpa)
        read_name = input('Enter your name:')
        self.set_name(read_name)
        read_address = input('Enter your Address:')
        self.set_address(read_address)
        read_student_id = int(input('Enter your ID Number:'))
        self.set_id(read_student_id)

student = Student()
try:
    student.read()
except Exception as e:
    print(f'{str(e)}')


print("\nStudent information:")
student.print_info()



