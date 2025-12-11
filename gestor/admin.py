from django.contrib import admin
from .models import Tarea


@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'usuario', 'importante', 'creada', 'fecha_completada')
    list_filter = ('importante', 'creada', 'fecha_completada')
    search_fields = ('titulo', 'descripcion', 'usuario__username')
    readonly_fields = ('creada',)
    date_hierarchy = 'creada'
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('titulo', 'descripcion', 'usuario')
        }),
        ('Estado', {
            'fields': ('importante', 'creada', 'fecha_completada')
        }),
    )