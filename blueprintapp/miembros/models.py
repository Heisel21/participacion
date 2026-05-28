from blueprintapp.app import db

class Miembro(db.Model):
    __tablename__ = 'miembros'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)

    def __repr__(self):
        return f'<Miembro: {self.nombre} - {self.email}>'