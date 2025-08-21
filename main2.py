class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id
        print(f"Employee created: {self.name}, ID: {self.emp_id}")
    def __del____(self):
        print(f"Employee {self.name} (ID: {self.emp_id}) deleted")
    
    def Create_obj():
        print("greate new Employee")
        name = input("Enter employee name: ")
        emp_id = input("Enter employee ID: ")
        print( "Making object....")
        obj = Employee(name, emp_id)
        print('function end...(object stills exists)')
        return obj
print("calling Create_obj() function....")

def Create_obj():
    raise NotImplementedError

obj = Create_obj()
print("program end... ")
print('deleting object manually...')
del obj
print("Object deletion complete.")

