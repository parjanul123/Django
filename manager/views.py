from django.shortcuts import render
from django.views.generic import CreateView

from manager.forms import ManagerForm
from manager.models import Manager
#CreateView - o clasa generica implementata de Django folosit pentru a salva datele dintr-un formular in baza de date


class ManagerCreateView(CreateView):
    template_name = 'manager/create_manager.html'  #calea catre fisierul html unde va fi implementat formularul
    model = Manager   # pentru definirea formularul in interfata, implicit salvarea datelor
    form_class = ManagerForm
    success_url = '/' # in momentul salvarii datelor din formular utilizatorul va fi redirectionat pe pagina specificata aici