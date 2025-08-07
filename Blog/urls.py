from django.urls import path
from . import views

urlpatterns = [
    path('',views.Affche_blog, name="home"),
    path('liste/',views.Affche_blog,name="liste_blog",),
    path('Add/',views.Add,name="Add",),
    path('delete/<int:id>',views.delete,name="delete",),
    path('modif/<int:id>',views.modif,name="modif",),
]