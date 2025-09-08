# lab5_navigation_py
# Simulating Information Architecture & Navigation (single program)

print("Welcome to HUman-Computer Interaction!")
print("Exploring Information Architecture with Python...\n")

website_name = "HCI Demo Site"
author = "Barbie Villarias"
print("Website", website_name)
print("Author:", author, "\n")

section = {
    "Home": "Welcome to the Homepage. This is where users first arrive.",
    "About": "About page: mission, team, and background information.",
    "Services": "Services page: see the list of services we provide.",
    "Contact": "Contact page: email and phone details."
}

services = ["Web Design", "App Development", "Data Analyst"]

def show_menu():
    print("=== Navigation Menu ===")
    for key in section.keys():
        print("-", key)
    print("- Exit (type 'Exit' to quit)\n")

while True:
    show_menu()
    choice = input("Where do you want go? (Type page name or 'Exit'): ").strip()

    if choice.lower() == "exit":
        print("\nThank you for exploring the system. Goodbye!")
        break

    matched = None
    for page in section:
        if choice.lower() == page.lower():
            matched = page
            break

    if matched:
        print(f"\nYou are now on the {matched} page.")
        print("Content:", section[matched])

        if matched == "Services":
            print("\nOur Services:")
            for s in services:
                print("-", s)
    
    else:  
        print("\nPage not found. Please choose a valid page from the menu.\n")

    go_back = input("\nDo you want to visit another page? (y/n): ").strip().lower()
    if go_back == "n":
        print("\nEnding session. Thank you!")
        break
    else:
        print("")
