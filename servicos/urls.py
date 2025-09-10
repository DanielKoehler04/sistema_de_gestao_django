from django.urls import path
from servicos import views

app_name = 'servicos'

urlpatterns = [
    path('', views.index, name='index'),
    path('search/', views.search, name='search'),

    #Servicos
    path('servs/create', views.create, name='create'),
    path('servs/<int:servico_id>/update', views.update, name='update'),
    path('servs/<int:servico_id>/detail', views.servico, name='servico'),
    path('servs/<int:servico_id>/delete', views.delete, name='delete')
    
]
