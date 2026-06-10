from django.contrib import admin
from .models import Audiovisual, ChatMessage

@admin.register(Audiovisual)
class AudiovisualAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'genero', 'anio')
    search_fields = ('titulo', 'categoria', 'genero')
    list_filter = ('categoria', 'genero', 'anio')

    # Filtrar géneros según la categoría seleccionada
    def formfield_for_choice_field(self, db_field, request, **kwargs):
        if db_field.name == "genero":
            categoria = request.GET.get("categoria", None)
            if categoria == "peliculas":
                kwargs["choices"] = [
                    ("accion", "Acción"),
                    ("terror", "Terror"),
                    ("comedia", "Comedia"),
                    ("drama", "Drama"),
                ]
            elif categoria == "series":
                kwargs["choices"] = [
                    ("cienciaficcion", "Ciencia Ficción"),
                    ("policiaca", "Policiaca"),
                    ("comedia", "Comedia"),
                    ("drama", "Drama"),
                ]
            elif categoria == "animados":
                kwargs["choices"] = [
                    ("infantil", "Infantil"),
                    ("aventura", "Aventura"),
                    ("otros", "Otros"),
                ]
            else:
                kwargs["choices"] = db_field.choices
        return super().formfield_for_choice_field(db_field, request, **kwargs)

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('username', 'created_at', 'message')
    search_fields = ('username', 'message')
    readonly_fields = ('created_at',)
