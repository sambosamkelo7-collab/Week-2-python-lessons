def convert_temperature():
    print("=== Temperature Converter ===")
    
    # Ask for temperature
    temp = float(input("Enter the temperature value: "))
    
    # Ask for conversion choice
    print("Convert to:")
    print("1. Celsius")
    print("2. Fahrenheit")
    choice = input("Enter 1 or 2: ")
    
    # Perform conversion
    if choice == "1":
        # Fahrenheit → Celsius
        celsius = (temp - 32) * 5/9
        print(f"{temp}°F is equal to {celsius:.2f}°C")
    
    elif choice == "2":
        # Celsius → Fahrenheit
        fahrenheit = (temp * 9/5) + 32
        print(f"{temp}°C is equal to {fahrenheit:.2f}°F")
    
    else:
        print("Invalid choice! Please enter either 1 or 2.")

# Run the program
convert_temperature()
