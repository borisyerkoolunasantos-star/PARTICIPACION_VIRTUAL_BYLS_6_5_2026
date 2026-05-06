from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///libreria.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

libro_genero = db.Table(
    "libro_genero",
    db.Column("libro_id",  db.Integer, db.ForeignKey("libros.id"),  primary_key=True),
    db.Column("genero_id", db.Integer, db.ForeignKey("generos.id"), primary_key=True)
)

class Autor(db.Model):
    __tablename__ = "autores"
    id           = db.Column(db.Integer,     primary_key=True)
    nombre       = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(100))
    libros       = db.relationship("Libro", back_populates="autor", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Autor: {self.nombre} ({self.nacionalidad})>"

class Genero(db.Model):
    __tablename__ = "generos"
    id     = db.Column(db.Integer,    primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)
    libros = db.relationship("Libro", secondary=libro_genero, back_populates="generos")

    def __repr__(self):
        return f"<Genero: {self.nombre}>"

class Libro(db.Model):
    __tablename__ = "libros"
    id       = db.Column(db.Integer,      primary_key=True)
    titulo   = db.Column(db.String(200),  nullable=False)
    anio     = db.Column(db.Integer)
    autor_id = db.Column(db.Integer, db.ForeignKey("autores.id"), nullable=False)
    autor    = db.relationship("Autor",  back_populates="libros")
    generos  = db.relationship("Genero", secondary=libro_genero, back_populates="libros")

    def __repr__(self):
        return f"<Libro: '{self.titulo}' ({self.anio})>"

def init_db():
    with app.app_context():
        db.create_all()
        print("Tablas creadas correctamente")


def insertar_datos():
    with app.app_context():
        g1 = Genero(nombre="Inteligencia Artificial")
        g2 = Genero(nombre="Matematicas Discreta")
        g3 = Genero(nombre="Aventura Humanistica")
        g4 = Genero(nombre="Analisis Matematico I")

        a1 = Autor(nombre="Gabriel Quispe",   nacionalidad="Boliviano")
        a2 = Autor(nombre="Yerko Luna",   nacionalidad="Argentina")
        a3 = Autor(nombre="Diego Mamani",     nacionalidad="Boliviano")

        l1 = Libro(titulo="El Futuro de la IA",         anio=2023, autor=a1, generos=[g1, g2])
        l2 = Libro(titulo="Logica y Pensamiento",       anio=2020, autor=a1, generos=[g4, g2])
        l3 = Libro(titulo="Ecuaciones diferenciales",       anio=2022, autor=a2, generos=[g3])
        l4 = Libro(titulo="Redes Neuronales Modernas",  anio=2021, autor=a2, generos=[g1])
        l5 = Libro(titulo="Integrales", anio=2019, autor=a3, generos=[g4, g3])

        db.session.add_all([g1, g2, g3, g4, a1, a2, a3, l1, l2, l3, l4, l5])
        db.session.commit()
        print("Autores, libros y generos insertados correctamente")


def consultar_datos():
    with app.app_context():
        print("\n" + "="*50)
        autores = Autor.query.all()
        for a in autores:
            print(f"\n{a}")
            for l in a.libros:
                generos_str = ", ".join([g.nombre for g in l.generos])
                print(f"    {l}  ->  Generos: [{generos_str}]")

        print("\n" + "="*50)
        generos = Genero.query.all()
        for g in generos:
            print(f"\n{g}")
            for l in g.libros:
                print(f"    {l}  ->  Autor: {l.autor.nombre}")


def actualizar_datos():
    with app.app_context():
        libro = Libro.query.filter_by(id=1).first()
        if libro:
            print(f"\nAntes: {libro}")
            libro.titulo = "El Futuro de la IA - Edicion Avanzada"
            db.session.commit()
            print(f"Despues: {libro}")
        else:
            print("Libro no encontrado")


def eliminar_datos():
    with app.app_context():
        autor = Autor.query.filter_by(id=1).first()
        if autor:
            print(f"\nEliminando: {autor}")
            db.session.delete(autor)
            db.session.commit()
            print("Autor eliminado correctamente en cascada")
        else:
            print("Autor no encontrado")


if __name__ == "__main__":
    #init_db()
    #insertar_datos()
    #consultar_datos()
    #actualizar_datos()
    #consultar_datos()
    eliminar_datos()
    consultar_datos()