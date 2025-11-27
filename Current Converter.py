def currency_converter():
    # You can update this rate any time
    usd_to_zar_rate = 18.50   # Example rate
    zar_to_usd_rate = 1 / usd_to_zar_rate

    print("=== Currency Converter (USD ↔ ZAR) ===")
    print("1. Convert USD to ZAR")
    print("2. Convert ZAR to USD")
    
    choice = input("Choose an option (1 or 2): ")

    if choice == "1":
        amount = float(input("Enter amount in USD: "))
        result = amount * usd_to_zar_rate
        print(f"{amount} USD = {result:.2f} ZAR")

    elif choice == "2":
        amount = float(input("Enter amount in ZAR: "))
        result = amount * zar_to_usd_rate
        print(f"{amount} ZAR = {result:.2f} USD")

    else:
        print("Invalid choice. Please select 1 or 2.")

currency_converter()
