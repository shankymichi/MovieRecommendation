class Movie:
    def __init__(self, title=None, description=None, poster=None, embedding=None):
        self.title = title
        self.description = description
        self.poster = poster
        self.embedding = embedding

    def getTitle(self):
        return self.title

    def setTitle(self, title):
        self.title = title

    def getPoster(self):
        return self.poster

    def setPoster(self, poster):
        self.poster = poster

    def getDescription(self):
        return self.description

    def setDescription(self, description):
        self.description = description

    def getEmbedding(self):
        return self.embedding

    def setEmbedding(self, embedding):
        self.embedding = embedding