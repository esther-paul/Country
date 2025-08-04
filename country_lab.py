# Esther Paul
# CIS261
# Country

def display_menu():
    """
    Function to display the heading and menu choices
    """
    print("The Country List Program\n")
    print("COMMAND MENU")
    print("view - View a country")
    print("add  - Add a country")
    print("del  - Delete a country")
    print("exit - Exit program\n")

def create_country_dictionary():
    """
    Function to prepopulate a dictionary with country key and name
    Minimum of three countries must be in the original dictionary
    """
    return {
            "US": "United States",
            "CA": "Canada",
            "IN": "India"
        }

def view_country(country_dict):
    """
    Function to view a country
    Display all keys using for..in loop, then user enters key to see country
    Handle invalid keys with error message
    """
    print("Country codes:")
    for code in country_dict:
        print(code)
    print()

    code = input("Enter country code: ").upper()
    if code in country_dict:
        print("Country name:", country_dict[code], "\n")
    else:
        print("No country found with that code.\n")


def add_country(country_dict):
    """
    Function to add a country to the dictionary
    Handle existing keys with error message
    """
    code = input("Enter country code: ").upper()
    if code in country_dict:
        print("That country code already exists.\n")
    else:
        name = input("Enter country name: ")
        country_dict[code] = name
        print(f"{name} was added.\n")

def delete_country(country_dict):
    """
    Function to delete a country from the dictionary
    Handle invalid keys with error message
    """
    code = input("Enter country code: ").upper()
    if code in country_dict:
        removed = country_dict.pop(code)
        print(f"{removed} was deleted.\n")
    else:
        print("No country found with that code.\n")

def main():
    """
    Main program function
    """
    display_menu()
    countries = create_country_dictionary()

    while True:
        command = input("Command: ")

        if command == "view":
            view_country(countries)
        elif command == "add":
            add_country(countries)
        elif command == "del":
            delete_country(countries)
        elif command == "exit":
            print("Bye!")
            break
        else:
            print("Not a valid command. Please try again.\n")

if __name__ == "__main__":
    main()