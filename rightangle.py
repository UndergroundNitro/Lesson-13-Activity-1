print("Right Angle Triangle Pattern")
varstr=input("Enter the character to be used in the pattern: ")
varint=int(input("Enter the number of rows for the pattern: "))
for i in range(1, varint + 1):
    print(varstr * i)