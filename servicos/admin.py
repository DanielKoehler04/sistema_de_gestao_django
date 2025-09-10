from django.contrib import admin
from servicos.models import Servicos

@admin.register(Servicos)
class ServicosAdmin(admin.ModelAdmin):
    list_display = 'id', 'name', 'tel', 'first_value', 'end_value'
    
    search_fields = 'id', 'name', 'tel'
    

# Register your models here.
