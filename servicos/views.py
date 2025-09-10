from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, DeleteView, DetailView, UpdateView
from servicos.models import Servicos
from django.urls import reverse
from servicos.forms import ServicoForm
from django.db.models import Q

def index(request):
    
    servicos = Servicos.objects.filter().order_by('id')

    context = {
        'servicos': servicos,
        'site_title': 'Sistema de Agendamento'
    }

    return render(
        request,
        'servicos/index.html',
        context
    )

def servico(request, servico_id):
    single_servico = get_object_or_404(Servicos, pk=servico_id)
    total_value = single_servico.first_value + single_servico.end_value
    
    
    context = {
        'servico' : single_servico,
        'site_title': f'{single_servico.name}',
        'value': format(total_value, '.2f').replace('.', ',')
    }

  

    return render(
        request,
        'servicos/servico.html',
        context
    )

def create(request):
    form_action = reverse('servicos:create')

    if request.method == 'POST':
        form = ServicoForm(request.POST)

        context = {
            'form': form,
            'form_action': form_action,
        }

        if form.is_valid():
            form.save()
            return redirect('servicos:index')

    else:
        context = {
            'form': ServicoForm(),
            
        }

    return render(
        request,
        'servicos/create_servico.html',
        context
    )

def update(request, servico_id):
    service = get_object_or_404(Servicos, pk=servico_id)
    
    form_action = reverse('servicos:update', args=(servico_id,))
    
    if request.method == 'POST':
        form = ServicoForm(request.POST, instance=service)

        context = {
            'form': form,
            'form_action':form_action,
            'update': {'value':True}
        }

        if form.is_valid():
            service = service.save()
            return redirect('servicos:index')
    
    else:
        context = {
            'form': ServicoForm(instance=service),
            'form_action': form_action,
            'update': {'value': True}
        }

    return render(
        request,
        'servicos/create_servico.html',
        context
    )

def delete(request, servico_id):
    service = get_object_or_404(Servicos, pk=servico_id)
    service.delete()
    return redirect('servicos:index')

def search(request):
    search_value = request.GET.get('q', '').replace('-', '').strip()

    if search_value == '':
        return redirect('servicos:index')
    
    servicos = Servicos.objects.filter().filter(
            Q(name__icontains=search_value) |
            Q(id__icontains=search_value) |
            Q(tel__icontains=search_value) 
            ).order_by('id')
    
    context = {
        'servicos': servicos,
        'sitle_title': 'Pesquisa -'
    }
    return render(
        request,
        'servicos/index.html',
        context
    )