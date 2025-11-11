class Photo:
    def __init__(self, id, property_id, url):
        self.id = id
        self.property_id = property_id
        self.url = url

    def __repr__(self):
        return f"Photo({self.id}, {self.property_id}, {self.url})"
    
    def __eq__(self, other):
        return self.__dict__ == other.__dict__