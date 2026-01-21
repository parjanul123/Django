import datetime
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.shortcuts import render
from django.views.generic import CreateView
from django.contrib.auth.views import LoginView

from userextend.forms import SignUpForm
from userextend.models import Logs


class UserCreateView(CreateView):
    template_name = 'userextend/create_user.html'
    model = User
    form_class = SignUpForm
    success_url = '/login/'


    def form_valid(self, form):
        if form.is_valid():
            # new_user = form.save() # Datele din formular sunt salvate in tabela respectiva
            new_user = form.save(commit=False) # Opresc ca datele sa fie salvate in db

            new_user.first_name = new_user.first_name.title()
            new_user.last_name = new_user.last_name.title()

            new_user.save()

            text = f"{new_user.first_name} {new_user.last_name} a fost adaugat cu success"
            Logs.objects.create(text=text, created=datetime.datetime.now())

            title="Welcome!"
            content=f'Hello {new_user.first_name},{new_user.last_name}! Your account has been created successfully.'
            send_mail(
                subject=title,
                message=content,
                from_email='',
                recipient_list=[],
                )
            


        return super(UserCreateView, self).form_valid(form)