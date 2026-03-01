from django.urls import path
from . import views
from .views import NewsListView, NewsDetailView, NewsCreateView

app_name = 'news'

urlpatterns = [
    # Function-Based Views
    path('', NewsListView.as_view(), name='news_list'),
    path('<int:pk>/', NewsDetailView.as_view(), name='news_detail'),
    path('create/', views.create_news, name='create_news'),

    # Class-Based Views
    path('cbv/', NewsListView.as_view(), name='news_list_cbv'),
    path('cbv/<int:pk>/', NewsDetailView.as_view(), name='news_detail_cbv'),
    path('cbv/create/', NewsCreateView.as_view(), name='create_news_cbv'),
]
