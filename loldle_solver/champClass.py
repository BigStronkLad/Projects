class Champion:

    def __init__(self, championName, gender, positions, species, resource, rangeType, regions, releaseYear):
        self.championName = championName
        self.gender = gender
        self.positions = positions
        self.species = species
        self.resource = resource
        self.rangeType = rangeType
        self.regions = regions
        self.releaseYear = releaseYear

    def __str__(self):
        return f"Champ: {self.championName}, Gender: {self.gender}, Positions: {self.positions}, Species: {self.species}, Resource: {self.resource}, Range type: {self.rangeType}, Regions: {self.regions}, Release Year: {self.releaseYear}\n"


    def info(self, value):
        if value == 1:
            return self.championName
        elif value == 2:
            return self.gender
        elif value == 3:
            return self.positions 
        elif value == 4:
            return self.species
        elif value == 5:
            return self.resource 
        elif value == 6:
            return self.rangeType 
        elif value == 7:
            return self.regions
        elif value == 8:
            return self.releaseYear