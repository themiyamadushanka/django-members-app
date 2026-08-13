from django.shortcuts import render
from django.http import HttpResponse,HttpResponseRedirect
from django.template import loader
from django.urls import reverse
from .models import Table
# Create your views here.



def detail(request,id):
    print(id)
    myid = Table.objects.get(id=id)
    templates = loader.get_template('detail.html')
    context = {
        'myids' : myid,
        }

    return HttpResponse(templates.render(context,request))

def main(request):
    template = loader.get_template('index.html')
    blogs = Table.objects.all().values()
    context ={
        'post' : blogs
    }
    return HttpResponse(template.render(context,request))

def add(request):
    template = loader.get_template('input.html')
    return HttpResponse(template.render({},request))

def addrecord(request):
    x = request.POST.get('name')
    y = request.POST.get('article')
    table = Table(name = x ,text = y)
    table.save()
    return HttpResponseRedirect(reverse('main'))