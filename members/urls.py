from django.urls import path
from . import views


urlpatterns =[
    path('', views.main , name = "main"),
    #path('member/' , views.member, name='member'  ),
    path('add/', views.add , name ='add'),
    path('add/addrecord/', views.addrecord, name='addrecord'),
    path('detail/<int:id>', views.detail, name='detail'),



]