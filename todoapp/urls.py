
from django.urls import path
from . import views

urlpatterns = [
  path("",views.todohome, name="home-todo"),
  path("add/",views.taskadd, name="addtask"),
  path("remove/<int:pk>/",views.removetask, name="removetask"),
  path("mark/<int:pk>/",views.marktask, name="marktask"),
  path("un_mark/<int:pk>/",views.un_marktask, name="unmarktask"),
  path("edit_task/<int:pk>/",views.edit_task, name="edit_task"),
  
  
]
