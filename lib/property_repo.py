from lib.property import *

class PropertyRepo:
    def __init__(self, connection):
        self._connection = connection

    def all(self):
        #Joining Photos on property_id
        rows = self._connection.execute('''SELECT Properties.*, Photos.url FROM Properties LEFT JOIN Photos ON Properties.property_id = Photos.property_id ORDER BY Properties.property_id''')
        properties_dict = {} #key = property_id, value = Property instance
        for row in rows:
            property_id = row['property_id']
            if property_id not in properties_dict:
                single_property = Property(
                    row['property_id'], 
                    row['user_id'], 
                    row['title'], 
                    row['description'],
                    None, 
                    row['price'], 
                    row['address'], 
                    row['city'], 
                    row['votes'], 
                    row['property_type'], 
                    row['no_rooms'], 
                    row['is_booked']
                    )

                single_property.photo_urls = []

                properties_dict[property_id] = single_property

            if row['url']:
                properties_dict[property_id].photo_urls.append(row['url'])
        return list(properties_dict.values())
    
    def get_by_property_id(self, property_id):
        rows = self._connection.execute('''SELECT Properties.*, Photos.url FROM Properties LEFT JOIN Photos ON Properties.property_id = Photos.property_id WHERE Properties.property_id = %s''', (property_id,))
        
        property_instance = None

        for row in rows:
            if property_instance is None:
                property_instance = Property(
                    row['property_id'],
                    row['user_id'],
                    row['title'],
                    row['description'],
                    None,
                    row['price'],
                    row['address'],
                    row['city'],
                    row['votes'],
                    row['property_type'],
                    row['no_rooms'],
                    row['is_booked']
                )
                property_instance.photo_urls = []

            if row['url']:
                property_instance.photo_urls.append(row['url'])

        return property_instance
    
    def get_by_location(self, location):
        rows = self._connection.execute('''SELECT Properties.*, Photos.url FROM Properties LEFT JOIN Photos ON Properties.property_id = Photos.property_id WHERE Properties.city = %s ORDER BY Properties.property_id''', (location,))
        
        properties_dict = {}  # key = property_id, value = Property instance
        
        for row in rows:
            property_id = row['property_id']
            
            if property_id not in properties_dict:
                single_property = Property(
                    row['property_id'], 
                    row['user_id'], 
                    row['title'], 
                    row['description'], 
                    None, 
                    row['price'], 
                    row['address'], 
                    row['city'], 
                    row['votes'], 
                    row['property_type'], 
                    row['no_rooms'], 
                    row['is_booked']
                )
                single_property.photo_urls = []
                properties_dict[property_id] = single_property
            
            if row['url']:
                properties_dict[property_id].photo_urls.append(row['url'])
        
        return list(properties_dict.values())
    
    def all_from_most_popular_to_least(self):
        rows = self._connection.execute('''
            SELECT Properties.*, Photos.url
            FROM Properties
            LEFT JOIN Photos ON Properties.property_id = Photos.property_id
            ORDER BY Properties.votes DESC
        ''')

        properties_dict = {}
        for row in rows:
            property_id = row['property_id']
            if property_id not in properties_dict:
                single_property = Property(
                    row['property_id'], 
                    row['user_id'], 
                    row['title'], 
                    row['description'], 
                    None,
                    row['price'],
                    row['address'], 
                    row['city'], 
                    row['votes'],
                    row['property_type'], 
                    row['no_rooms'], 
                    row['is_booked']
                )
                single_property.photo_urls = []
                properties_dict[property_id] = single_property

            if row['url']:
                properties_dict[property_id].photo_urls.append(row['url'])

        return list(properties_dict.values())
    
    """
    Marks a property as booked in the database.
    """
    def mark_as_booked(self, property_id, booked):
        self._connection.execute(
            "UPDATE Properties SET is_booked = %s WHERE property_id = %s",
            (booked, property_id)
        )