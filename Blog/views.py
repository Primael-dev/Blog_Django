from django.shortcuts import render,redirect,get_object_or_404
from .models import Blog
from .forms import BlogForm

# Create your views here.
def Affche_blog(request):
    les_blogs=Blog.objects.all()
    return render(request,'Blog/All_Blogs.html',{'les_blogs':les_blogs})

def home(request):
    return render(request, 'Blog/All_Blogs.html')

def Add(request):
    form=BlogForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect("home")
    return render(request,'Blog/formulaire.html',{'form':form})

def delete(request,id):
    blog=get_object_or_404(Blog,id=id)
    if request.method=="POST":
        blog.delete()
        return redirect("home")
    return render(request,'Blog/confirmer.html',{'blog':blog})

def modif(request,id):
    blog=get_object_or_404(Blog,id=id) 
    form=BlogForm(request.POST or None,request.FILES or None,instance=blog)
    if form.is_valid():
        form.save()
        return redirect("home")
    return render(request,'Blog/formulaire.html',{'form':form})