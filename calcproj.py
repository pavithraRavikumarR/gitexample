class CalculatorProject:
    def __init__(self):
        self.a = int(input('enter the a value:'))
        self.b = int(input('enter the b value:'))
        self.automatic()
    
    def automatic(self):
        user_input = input('''
            Enter + to add
            Enter - to subtract
            Enter * to multiply
            Enter / to divide
            Enter % to get reminder
            Enter // to get quotient
            ''')
        
        if user_input == '+':
            print(self.addition())
        
        elif user_input == '-':
            print(self.subtract())
            
        elif user_input == '*':
            print(self.multiplication())
        
        elif user_input == '/':
            print(self.division())

        elif user_input == '%':
            print(self.modulo())
        
        elif user_input == '//':
            print(self.floor())

    def addition(self):
        return self.a + self.b
    def subtract(self):
        return self.a - self.b
    def multiplication(self):
        return self.a * self.b
    def division(self):
        return self.a / self.b
    def modulo(self):
        return self.a % self.b
    def floor(self):
        return self.a // self.b
    
    
obj = CalculatorProject()