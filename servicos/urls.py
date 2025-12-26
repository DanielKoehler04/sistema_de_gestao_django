from django.urls import path
from servicos import views

app_name = 'servicos'

urlpatterns = [
    path('', views.index, name='index'),
    path('search/', views.search, name='search'),
    path('search-concluidos/', views.search_concluido, name='search_concluido'),
    path('servs/concluidos', views.concluidos, name='concluido'),
    path('servs/faturamento', views.faturamentos, name='faturamento'),

    #Users
    path('user/register', views.register_view, name='register'),
    path('user/login', views.login_view, name='login'),
    path('user/logout', views.logout_view, name='logout'),

    #Servicos
    path('servs/create', views.create, name='create'),
    path('servs/<int:servico_id>/update', views.update, name='update'),
    path('servs/<int:servico_id>/detail', views.servico, name='servico'),
    path('servs/<int:servico_id>/delete', views.delete, name='delete')
    
]
