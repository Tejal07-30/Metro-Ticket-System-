class Station:
    def __init__(self, station_id, name, line_name):
        self.station_id = station_id
        self.name = name
        self.line_name = line_name

    def __str__(self):
        return f"{self.name} (Line: {self.line_name})"

