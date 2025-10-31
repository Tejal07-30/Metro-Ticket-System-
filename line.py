from station import Station

class Line:
    def __init__(self, lineid, name):
        self.lineid = lineid
        self.name = name
        self.stations = []   # list to store station objects

    def add_station(self, station):
        self.stations.append(station)

    def display_stations(self):
        for s in self.stations:
            print(s)

    def __str__(self):
        return f"Line: {self.name}"
