class Converter:
    def __init__(self, number):
        self.number = number

    def to_binary(self):
        return bin(self.number)

    def to_octal(self):
        return oct(self.number)

    def to_hexadecimal(self):
        return hex(self.number)

def main():
    while True:
        print("Formatga o'zgartirish uchun quyidagi buyruqlardan birini tanlang:")
        print("1. Binary format")
        print("2. Octal format")
        print("3. Hexadecimal format")
        print("4. Barcha formatlarga o'zgartirish")
        print("5. Dasturni to'xtatish")
        choice = input("Buyruqni kiriting: ")
        if choice == '1':
            number = int(input("Sonni kiriting: "))
            converter = Converter(number)
            print(f"Binary format: {converter.to_binary()}")
        elif choice == '2':
            number = int(input("Sonni kiriting: "))
            converter = Converter(number)
            print(f"Octal format: {converter.to_octal()}")
        elif choice == '3':
            number = int(input("Sonni kiriting: "))
            converter = Converter(number)
            print(f"Hexadecimal format: {converter.to_hexadecimal()}")
        elif choice == '4':
            number = int(input("Sonni kiriting: "))
            converter = Converter(number)
            print(f"Binary format: {converter.to_binary()}")
            print(f"Octal format: {converter.to_octal()}")
            print(f"Hexadecimal format: {converter.to_hexadecimal()}")
        elif choice == '5':
            break
        else:
            print("Noto'g'ri buyruq. Iltimos, qayta urinib ko'ring.")

if __name__ == "__main__":
    main()