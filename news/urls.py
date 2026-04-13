from django.urls import path, include
from . import views

urlpatterns = [
    path('',views.news_home,name='news_home'),
    path('edit/',views.edit_news,name='edit_news'),
    path('<int:pk>',views.newsDetailView.as_view(),name='news_detail'),
    path('<int:pk>/update',views.newsUpdateView.as_view(),name='news_update'),
    path('<int:pk>/delete',views.newsDeleteView.as_view(),name='news_delete'),

]