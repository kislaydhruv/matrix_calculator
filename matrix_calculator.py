import numpy as np 

class Matrix:
    # constructor
    def __init__(self,data):
        self.data = np.array(data)
    # to print
    def __str__(self):
        return str(self.data)
    # to add
    def add(self,other):
        result=self.data + other.data
        return Matrix(result)
    # to multiply
    def multiply(self,other):
        result=self.data@other.data
        return Matrix(result)
    # for transpose
    def transpose(self):
        result = self.data.T
        return Matrix(result)
    # for determinant
    def determinant(self):
        return np.linalg.det(self.data)
    
    
    # to find inverse
    def inverse(self):
        if self.determinant() == 0:
            return "Matrix is not invertible (determinant is 0)"
        result = np.linalg.inv(self.data)
        return Matrix(result)
    
    
# to take input 
def get_matrix_input(name):
    rows = int(input(f"Enter number of rows for {name}: "))
    cols = int(input(f"Enter number of columns for {name}: "))
    data = []
    print(f"Enter {name} row by row (space-separated numbers):")
    for i in range(rows):
        # for taking inputs in the. form of list 
        row = list(map(float, input(f"Row {i+1}: ").split()))
        data.append(row)
    return Matrix(data)


def menu():
    while True:
        print("\n--- Matrix Calculator ---")
        print("1. Add two matrices")
        print("2. Multiply two matrices")
        print("3. Transpose a matrix")
        print("4. Determinant of a matrix")
        print("5. Inverse of a matrix")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            m1 = get_matrix_input("Matrix A")
            m2 = get_matrix_input("Matrix B")
            print("Result:")
            print(m1.add(m2))

        elif choice == "2":
            m1 = get_matrix_input("Matrix A")
            m2 = get_matrix_input("Matrix B")
            print("Result:")
            print(m1.multiply(m2))

        elif choice == "3":
            m1 = get_matrix_input("Matrix")
            print("Result:")
            print(m1.transpose())

        elif choice == "4":
            m1 = get_matrix_input("Matrix")
            print("Determinant:")
            print(m1.determinant())

        elif choice == "5":
            m1 = get_matrix_input("Matrix")
            print("Inverse:")
            print(m1.inverse())

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


menu()

    
    