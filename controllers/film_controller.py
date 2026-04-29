from database.db_manager import DBManager

class FilmController:
    def __init__(self):
        self.db = DBManager()

    def get_all_films(self):
        return self.db.fetch_all()

    def add_film(self, data):
        self.db.insert(data)

    def update_film(self, id_film, data):
        self.db.update(id_film, data)

    def delete_film(self, id_film):
        self.db.delete(id_film)