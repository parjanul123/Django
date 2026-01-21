from django.shortcuts import render
from django.views.generic import CreateView, ListView, UpdateView,DateDetailView, DeleteView

from employee.forms import EmployeeForm, EmployeeUpdateForm
from employee.models import Employee
#CreateView - o clasa generica implementata de Django folosit pentru a salva datele dintr-un formular in baza de date


class EmployeeCreateView(CreateView):
    template_name = 'employee/create_employee.html'  #calea catre fisierul html unde va fi implementat formularul
    model = Employee   # pentru definirea formularul in interfata, implicit salvarea datelor
    form_class = EmployeeForm
    success_url = '/' # in momentul salvarii datelor din formular utilizatorul va fi redirectionat pe pagina specificata aici
class EmployeeListView(ListView):
    template_name = 'employee/employee_list.html'
    model = Employee
    context_object_name = 'employees' 
class EmployeeUpdateView(UpdateView):
    template_name = 'employee/update_employee.html'
    model = Employee
    form_class = EmployeeUpdateForm
    success_url = '/employee_list/'
class EmployeeDeleteView(DeleteView):
    template_name = 'employee/delete_employee.html'
    model = Employee
    success_url = '/employee_list/'