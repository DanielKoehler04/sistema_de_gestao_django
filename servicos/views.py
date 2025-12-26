from django.shortcuts import render, redirect, get_object_or_404
from servicos.models import Servicos
from django.urls import reverse
from django.contrib import messages, auth
from servicos.forms import ServicoForm, ServicoFormUpdate, RegisterForm, UsernameForm
from django.db.models import Q
from django.utils import timezone
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

def register_view(request):
    form = RegisterForm()

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Usuário Registrado com sucesso')
            return redirect('servicos:login')
        
    context = {
        'form': form
    }

    return render(
        request,
        'login/register.html',
        context
    )

def login_view(request):

    form = UsernameForm(request)
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            auth.login(request, user)
            messages.success(request, 'Logado com sucesso!')
            return redirect('servicos:index')
        
        messages.error(request, 'Usuário ou Senha estão incorretos')

    context = {
        'form' : form
    }

    return render(
        request,
        'login/login.html',
        context
    )

@login_required(login_url='servicos:login')
def logout_view(request):
    auth.logout(request)
    return redirect('servicos:logout')


@login_required(login_url='servicos:login')
def index(request):

    print(request.user)
    username = request.user
    servicos_em_andamento = Servicos.objects.filter(status="andamento").order_by('id')
    servicos_concluidos = Servicos.objects.filter(status="concluido").order_by('id')

    data_atual = timezone.now()

    value_month = 0
    value_day = 0

    servicos_atual_mes = Servicos.objects.filter(
        created_date__year = data_atual.year,
        created_date__month = data_atual.month
    )

    servicos_atual_dia = Servicos.objects.filter(
        created_date__year = data_atual.year,
        created_date__month = data_atual.month,
        created_date__day = data_atual.day
    )
    
    for serv in servicos_atual_dia:
        value_day += serv.first_value

    for serv in servicos_atual_mes:
        value_month += serv.first_value


    order = ["-end_value", "end_value", "-date", "date", "name"]

    ordenar = request.GET.get("ordenar")

    for o in order:
        if o == ordenar:
            servicos_em_andamento = Servicos.objects.filter(status="andamento").order_by(o)
            break

    context = {
        'servicos': servicos_em_andamento,
        'servicos_concluidos': servicos_concluidos,
        'site_title': 'Sistema de Agendamento',
        'value_month': value_month,
        'value_day': value_day,
        'usuario':username
    }

    return render(
        request,
        'servicos/index.html',
        context
    )

@login_required(login_url='servicos:login')
def concluidos(request):
    servicos_concluidos = Servicos.objects.filter(status="concluido").order_by('id')
    servicos_em_andamento = Servicos.objects.filter(status="andamento").order_by('id')

    order = ["-end_value", "end_value", "-date", "date", "name"]

    ordenar = request.GET.get("ordenar")

    data_atual = timezone.now()

    value_month = 0
    value_day = 0

    servicos_atual_mes = Servicos.objects.filter(
        created_date__year = data_atual.year,
        created_date__month = data_atual.month
    )
    servicos_atual_dia = Servicos.objects.filter(
        created_date__year = data_atual.year,
        created_date__month = data_atual.month,
        created_date__day = data_atual.day
    )
    
    concluidos_mes = Servicos.objects.filter(
        status="concluido",
        created_date__year = data_atual.year,
        created_date__month = data_atual.month
    )

    for serv in servicos_atual_dia:
        value_day += serv.first_value

    for serv in servicos_atual_mes:
        value_month += serv.first_value
    
   

    for o in order:
        if o == ordenar:
            servicos_concluidos = Servicos.objects.filter(status="concluido").order_by(o)
            break

    context = {
        'servicos': servicos_concluidos,
        'servicos_em_andamento': servicos_em_andamento,
        'concluidos_mes': concluidos_mes,
        'site_title': 'Serviços Concluídos',
        'value_month': value_month,
        'value_day': value_day
    }

    return render(
        request,
        'servicos/concluido.html',
        context
    )

def servico(request, servico_id):
    single_servico = get_object_or_404(Servicos, pk=servico_id)
    total_value = single_servico.first_value + single_servico.end_value

    a = single_servico.date - single_servico.created_date
   
    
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

@login_required(login_url='servicos:login')
def create(request):
    form_action = reverse('servicos:create')
    if request.method == 'POST':
        form = ServicoForm(request.POST)
        context = {
            'form': form,
            'form_action': form_action,
        }

        if form.is_valid():
            service = form.save(commit=False)
            service.owner = request.user
            service.save()
            messages.success(request,'Serviço adicionado com sucesso')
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

@login_required(login_url='servicos:login')
def update(request, servico_id):
    service = get_object_or_404(Servicos, pk=servico_id, owner=request.user)
    print(service.status)
    form_action = reverse('servicos:update', args=(servico_id,))
    
    if request.method == 'POST':
        form = ServicoFormUpdate(request.POST, instance=service)

        context = {
            'form': form,
            'form_action':form_action,
            'update': {'value':True}
        }

        if form.is_valid():
            if service.status == 'andamento':
                print('and')
                service = service.save()
                messages.success(request,'Serviço editado com sucesso')
                return redirect('servicos:index')
            if service.status == 'concluido':
                print('conc')
                service = service.save()
                messages.success(request,'Serviço editado com sucesso')
                return redirect('servicos:concluido')
    
    else:
        context = {
            'form': ServicoFormUpdate(instance=service),
            'form_action': form_action,
            'update': {'value': True}
        }

    return render(
        request,
        'servicos/create_servico.html',
        context
    )

@login_required(login_url='servicos:login')
def delete(request, servico_id):
    service = get_object_or_404(Servicos, pk=servico_id, owner=request.user)
    service.delete()
    messages.success(request,'Serviço deletado com sucesso')
    return redirect('servicos:index')

@login_required(login_url='servicos:login')
def search(request):
    search_value = request.GET.get('q', '').replace('-', '').strip()

    if search_value == '':
        return redirect('servicos:index')
    
    servicos = Servicos.objects.filter(status="andamento").filter(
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

@login_required(login_url='servicos:login')
def search_concluido(request):
    search_value = request.GET.get('q', '').replace('-', '').strip()

    if search_value == '':
        return redirect('servicos:concluido')
    
    servicos = Servicos.objects.filter(status="concluido").filter(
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
        'servicos/concluido.html',
        context
    )


@login_required(login_url='servicos:login')
def faturamentos(request):
    servicos_concluidos = Servicos.objects.filter(status="concluido").order_by('id')
    servicos_em_andamento = Servicos.objects.filter(status="andamento").order_by('id')

    teste_servicos = Servicos.objects.filter(status="concluido").order_by('created_date')
    
    months = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro','Outubro', 'Novembro', 'Dezembro']
    faturament = {}

    data_atual = timezone.now()

    value_month = 0
    value_day = 0

    servicos_atual_mes = Servicos.objects.filter(
        created_date__year = data_atual.year,
        created_date__month = data_atual.month
    )
    servicos_atual_dia = Servicos.objects.filter(
        created_date__year = data_atual.year,
        created_date__month = data_atual.month,
        created_date__day = data_atual.day
    )
    
    for serv in servicos_atual_dia:
        value_day += serv.first_value

    for serv in servicos_atual_mes:
        value_month += serv.first_value
    
    for servs in teste_servicos:
        
        date = str(servs.created_date)
        year = date[0:4]
        month_number = date[5:7]
        month = months[int(month_number) - 1]
        
        if year not in faturament:
            faturament[year] = {}
        
        if month not in faturament[year]:
            faturament[year][month] = 0
            
        faturament[year][month] += servs.first_value
        
    context =  {
        'site-title': 'Faturamento',
        'faturamentos': faturament,
        'value_month': value_month,
        'value_day': value_day,
        'servicos_em_andamento': servicos_em_andamento,
        'servicos_concluidos': servicos_concluidos
    }

    return render(
        request,
        'servicos/faturamento.html',
        context
    )

