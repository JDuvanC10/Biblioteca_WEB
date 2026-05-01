import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'biblioteca_project.settings')
django.setup()

from biblioteca.models import Autor, Libro

Autor.objects.all().delete()

autor1 = Autor.objects.create(
    nombre="Gabriel García Márquez",
    nacionalidad="Colombiana"
)

autor2 = Autor.objects.create(
    nombre="Paulo Coelho",
    nacionalidad="Brasileña"
)

Libro.objects.create(
    titulo="Cien años de soledad",
    autor=autor1,
    fecha_publicacion="1967-05-30",
    resumen="Realismo mágico"
)

Libro.objects.create(
    titulo="El Peregrino",
    autor=autor2,
    fecha_publicacion="1987-01-25",
    resumen="Una novela autobiográfica que relata el viaje espiritual del autor a través del camino de Santiago"
)

print("✔ Datos creados correctamente")