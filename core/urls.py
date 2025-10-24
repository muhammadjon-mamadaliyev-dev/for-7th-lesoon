from django.urls import path
from . import views


urlpatterns = [
    path('hello/<str:ism>/', views.IndexView.as_view(), name="index"),
    path('home/', views.HomeView.as_view(), name="home"),
    path("books/", views.BookListView.as_view(), name="book_list"),
    path('', views.kirish, name="kirish"),
]
