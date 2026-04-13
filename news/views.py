from django.shortcuts import render,redirect,get_object_or_404
from .models import Artiles
from .forms import ArtilesForm
from news.models import Artiles
from users.models import Teacher
from django.views.generic import DetailView,UpdateView,DeleteView #измен страниц


def news_home(request):
    news = Artiles.objects.all()
    return render(request,'news/news_home.html',{'news':news})


class newsDetailView(DetailView):
    model = Artiles
    template_name = 'news/news_detail.html'
    context_object_name = 'article'

class newsUpdateView(UpdateView):
    model = Artiles
    template_name = 'news/create_news.html'
    fields = ['title','anons','full_text']

class newsDeleteView(DeleteView):
    model = Artiles
    success_url = '/news/edit'
    template_name = 'news/delete_news.html'


def createNews(request):
    error = ''
    if request.method == 'POST':
        form = ArtilesForm(request.POST)
        if form.is_valid():
            news = form.save(commit=False)
            news.teacher = Teacher.objects.get(user=request.user)
            news.save()

            return redirect('news_home')
        else:
            error = f'Ошибка: {form.errors}'
    else:
        form = ArtilesForm()

    return render(request, 'news/create_news.html', {'form': form, 'error': error})

def edit_news(request):
    teacher = Teacher.objects.get(user=request.user)
    news = Artiles.objects.filter(teacher=teacher)
    return render(request, 'news/edit_news.html', {'news':news,})


