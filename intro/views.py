from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def welcome_message(request):
    return HttpResponse("<h1>Hello world</h1>")


def welcome_back(request):
    return HttpResponse("<h1>Welcome back</h1>")


def it_innovations(request):
    context = {
        'innovations':[
            {
                'name': 'Cloud',
                'impact': 'A revolutionat modul in care se stocheaza informatiile si sunt accesate'
             },
             {
                 'name': 'Blockchain',
                 'impact': 'A transformat securitatea digitala si a introdus o noua era a tranzactiilor'
             },
             {
                 'name': 'Machine learning',
                 'impact': 'A accelerat automatizarea si analiza datelor'
             }
        ]
    }
    return render(request, 'intro/it_innovations_template.html', context)
def top_programming_languages(request):
    context= {
        'languages': [{'name':'Python'}, 
                      {'name':'JavaScript'}, 
                      {'name':'Java'},
                      {'name': 'C#'}, 
                      {'name':'Ruby'}]
    }

    return render(request, 'intro/top_programming_languages.html', context)