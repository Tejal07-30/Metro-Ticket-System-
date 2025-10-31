from data_manager import DataManager

dm = DataManager()
dm.load_lines()
dm.load_stations()

while True:
    print("\n--- Metro Ticket System ---")
    print("1. View all stations")
    print("2. Purchase ticket")
    print("3. View all purchased tickets")
    print("4. Show metro map")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        dm.display_all_stations()

    elif choice == '2':
        source = input("Enter source station: ")
        destination = input("Enter destination station: ")
        dm.purchase_ticket(source, destination)

    elif choice == '3':
         dm.display_all_tickets()

    elif choice == '4':
        dm.show_metro_map()
        
    elif choice == '5':
        print("Exiting system. Goodbye!")
        break
    
    else:
        print("Invalid choice. Please try again.")


