class MovieMatch:
    def __init__(self, title=None, description=None, match=0.0, poster=None):
        self.title = title
        self.description = description
        self.match = match
        self.poster = poster

    def getTitle(self):
        return self.title

    def setTitle(self, title):
        self.title = title

    def getDescription(self):
        return self.description

    def setDescription(self, description):
        self.description = description

    def getMatch(self):
        return self.match

    def setMatch(self, match):
        self.match = match

    def getPoster(self):
        return self.poster

    def setPoster(self, poster):
        self.poster = poster