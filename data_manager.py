import csv
import uuid
from station import Station
from line import Line
from ticket import Ticket

class DataManager:
    def __init__(self):
        self.stations = []
        self.lines = []

    def load_lines(self):
        with open("lines.csv", mode="r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                line_id = row["LineId"].strip()
                line_name = row["LineName"].strip()
                line = Line(line_id, line_name)
                self.lines.append(line)

    def load_stations(self):
        with open("stations.csv", mode="r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                station = Station(
                    row["StationId"].strip(),
                    row["Name"].strip(),
                    row["LineName "].strip()
                )
                self.stations.append(station)

    def display_all_stations(self):
        print("\nAvailable Stations:")
        for s in self.stations:
            print(f"{s.name} ({s.line_name})")

    def purchase_ticket(self, source_name, destination_name):
        source = next((s for s in self.stations if s.name.strip().lower() == source_name.strip().lower()), None)
        destination = next((s for s in self.stations if s.name.strip().lower() == destination_name.strip().lower()), None)

        if not source or not destination:
            print("Invalid station name entered.")
            return

        stations_crossed = abs(int(destination.station_id) - int(source.station_id)) + 1
        price = stations_crossed * 11
        ticket_id = str(uuid.uuid4())[:8]

        ticket = Ticket(ticket_id, source.name, destination.name, stations_crossed, price)
        print(f"Ticket ID: {ticket.ticket_id}")
        print(f"From: {ticket.source}")
        print(f"To: {ticket.destination}")
        print(f"Stations crossed: {ticket.stations_crossed}")
        print(f"Price: ₹{ticket.price}")
        with open('tickets.csv', mode='a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([ticket.ticket_id, ticket.source, ticket.destination, ticket.stations_crossed, ticket.price])
               
        if source.line_name != destination.line_name:
            interchange = None
            for s in self.stations:
                if s.line_name == source.line_name or s.line_name == destination.line_name:
                    if s.name.lower() == "rajiv chowk" or s.name.lower() == "kashmere gate":
                        interchange = s.name
                        break
                        
            if interchange:
                print(f"Note: You will need to change from {source.line_name} Line to {destination.line_name} Line at {interchange}.")
            else:
                print(f"Note: You will need to change from {source.line_name} Line to {destination.line_name} Line at an interchange station.")
           
    def display_all_tickets(self):
        try:
            with open("tickets.csv", mode="r") as file:
                reader = csv.DictReader(file)
                tickets = list(reader)

                if not tickets:
                    print("No tickets found.")
                    return

                print("\n--- All Purchased Tickets ---")
                for t in tickets:
                    print(f"Ticket ID: {t['TicketId']}")
                    print(f"From: {t['Source']}  →  To: {t['Destination']}")
                    print(f"Stations crossed: {t['StationsCrossed']}")
                    print(f"Price: ₹{t['Price']}")
                    print("-" * 40)
        except FileNotFoundError:
            print("No tickets file found yet.")





        

    def view_tickets(self):
        print("\n--- All Purchased Tickets ---")
        try:
            with open('tickets.csv', 'r') as f:
                reader = csv.reader(f)
                for row in reader:
                    print(f"Ticket ID: {row[0]}, From: {row[1]}, To: {row[2]}, Stations: {row[3]}, Price: ₹{row[4]}")
        except FileNotFoundError:
            print("No tickets found yet.")

    def show_metro_map(self):
        try:
            import networkx as nx
            import matplotlib.pyplot as plt

            G = nx.Graph()

        
            for line, stations in self.lines.items():
                nx.add_path(G, stations, line=line)

            pos = nx.spring_layout(G, seed=42)  
            plt.figure(figsize=(8, 6))
            nx.draw(
                G,
                pos,
                with_labels=True,
                node_color="lightblue",
                edge_color="gray",
                node_size=2000,
                font_size=10,
              )

            plt.title("Metro Map Visualization")
            plt.show()

        except ImportError:
            print("[!] Visualization libraries not installed.")
            print("Run 'pip install matplotlib networkx' to enable the metro map view.")
        
            


