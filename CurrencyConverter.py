# Simple Currency Converter in Python

def show_menu():
    print("\n--- Currency Converter ---")
    print("1. USD to EUR")
    print("2. EUR to USD")
    print("3. USD to ZAR")
    print("4. ZAR to USD")
    print("5. Exit")

def usd_to_eur(usd):
    return usd * 0.92   # Example rate

def eur_to_usd(eur):
    return eur * 1.09   # Example rate

def usd_to_zar(usd):
    return usd * 18.0   # Example rate

def zar_to_usd(zar):
    return zar / 18.0   # Example rate

def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            usd = float(input("Enter amount in USD: "))
            print(f"{usd} USD = {usd_to_eur(usd):.2f} EUR")
        elif choice == "2":
            eur = float(input("Enter amount in EUR: "))
            print(f"{eur} EUR = {eur_to_usd(eur):.2f} USD")
        elif choice == "3":
            usd = float(input("Enter amount in USD: "))
            print(f"{usd} USD = {usd_to_zar(usd):.2f} ZAR")
        elif choice == "4":
            zar = float(input("Enter amount in ZAR: "))
            print(f"{zar} ZAR = {zar_to_usd(zar):.2f} USD")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
