class MovieData:
    def __init__(self, title=None, description=None, poster=None):
        self.title = title
        self.description = description
        self.poster = poster

    def getTitle(self):
        return self.title

    def setTitle(self, title):
        self.title = title

    def getDescription(self):
        return self.description

    def setDescription(self, description):
        self.description = description

    def getPoster(self):
        return self.poster