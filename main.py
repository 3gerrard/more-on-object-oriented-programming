class IOSString:
    def __init__(self):
        self.str1 =""
    def get_string(self):
        self.str1 = input("Enter a string: ")
    def print_upper(self):
        print("String in uppercase: ", self.str1.upper())

string = IOSString()
string.get_string()
string.print_upper()