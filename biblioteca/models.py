from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator


def validar_Nombre(value):
    if not value.strip():
        raise ValidationError("No se aceptan campos vacíos")


def validar_Resumen(value):
    if len(value) < 20:
        raise ValidationError("Resumen corto")
    if len(value) > 200:
        raise ValidationError("Resumen largo")


class Autor(models.Model):
    nombre = models.CharField(
        max_length=100,
        verbose_name='Nombre',
        validators=[validar_Nombre]
    )
    nacionalidad = models.CharField(max_length=100, verbose_name='Nacionalidad')

    class Meta:
        ordering = ['nombre']
        verbose_name = 'Autor'
        verbose_name_plural = 'Autores'

    def __str__(self):
        return self.nombre


class Libro(models.Model):
    titulo = models.CharField(max_length=100, verbose_name='Titulo')
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='libros')
    fecha_publicacion = models.DateField(verbose_name='Fecha publicacion')
    resumen = models.TextField(
        verbose_name='Resumen',
        validators=[validar_Resumen]
    )

    class Meta:
        ordering = ['-fecha_publicacion', 'titulo']
        verbose_name = 'Libro'
        verbose_name_plural = 'Libros'

    def __str__(self):
        return self.titulo


class Resena(models.Model):
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE, related_name='resenas')
    texto = models.TextField(verbose_name='Descripcion')
    calificacion = models.IntegerField(
        verbose_name='Calificacion',
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    fecha = models.DateField(verbose_name='fecha')

    class Meta:
        ordering = ['-fecha']
        verbose_name = 'Reseña'
        verbose_name_plural = 'Reseñas'

    def __str__(self):
        return f"{self.libro} : {self.calificacion}/5"