from django.db import models

class Audiovisual(models.Model):
    titulo = models.CharField(max_length=200)
    caratula = models.ImageField(upload_to="caratulas/")
    descripcion_corta = models.TextField(blank=True, null=True)
    descripcion = models.TextField(blank=True, null=True)

    # Categorías principales
    CATEGORIAS = [
        ("Animados", "Animados"),
        ("Películas", "Películas"),
        ("Series", "Series"),
        ("Novelas", "Novelas"),
        ("Shows", "Shows"),
    ]
    categoria = models.CharField(max_length=20, choices=CATEGORIAS)

    # Géneros asociados
    GENEROS = [
        ("Acción", "Acción"),
        ("Aventura", "Aventura"),
        ("Terror", "Terror"),
        ("Comedia", "Comedia"),
        ("Drama", "Drama"),
        ("cienciaficcion", "Ciencia Ficción"),
        ("Policiaca", "Policiaca"),
        ("Romance", "Romance"),
    ]
    genero = models.CharField(max_length=30, choices=GENEROS, blank=True, null=True)

    # País de origen
    PAISES = [
        ("Cuba", "Cuba"),
        ("USA", "Estados Unidos"),
        ("España", "España"),
        ("México", "México"),
        ("Colombia", "Colombia"),
        ("Turca", "Turca"),
        ("Argentina", "Argentina"),
        ("Republica Dominicana", "Republica Dominicana"),
        
    ]
    pais = models.CharField(max_length=30, choices=PAISES, blank=True, null=True)

    anio = models.PositiveIntegerField(blank=True, null=True)

    def __str__(self):
        return self.titulo


class ChatMessage(models.Model):
    username = models.CharField(max_length=50)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{self.username}: {self.message[:30]}"
