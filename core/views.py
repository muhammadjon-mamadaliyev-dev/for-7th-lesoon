from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from django.views import View
from django.views.generic import TemplateView, ListView
from datetime import datetime
from .models import Book
# Create your views here.

def index(request: HttpRequest):
    return HttpResponse("<h1>Hello world</h1>")


class IndexView(View):
    def get(self, request, ism):
        return HttpResponse(f"Hello, {ism}!")
    
    def post(self,  request):
        return HttpResponse(f"Hello from post!")
    
    
class HomeView(TemplateView):
    template_name = "core/home.html"


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = "Welcome Home"
        context["hozirgi_vaqt"] = datetime.now()
        return context
    
class BookListView(ListView):
    model = Book
    template_name = 'core/book_list.html'
    context_object_name = 'books'
    ordering = ["published_date"] 
    
    
    
    def get_queryset(self):
        queryset = super().get_queryset()
        author_name = self.request.GET.get("author")

        if author_name:
            queryset = queryset.filter(author__icontains=author_name)
        return queryset
    
    
def kirish(request):
    return render(request, "core/kirish.html")
    
    
    
    