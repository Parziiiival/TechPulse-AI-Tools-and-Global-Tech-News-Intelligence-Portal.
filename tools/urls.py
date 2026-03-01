from django.urls import path
from . import views

app_name = 'tools'

urlpatterns = [
    # Function-Based Views
    path('', views.tool_list, name='tool_list'),
    path('tool/<int:pk>/', views.tool_detail, name='tool_detail'),
    path('tool/create/', views.create_tool, name='create_tool'),
    
    # Class-Based Views
    path('cbv/', views.ToolListView.as_view(), name='tool_list_cbv'),
    path('cbv/<int:pk>/', views.ToolDetailView.as_view(), name='tool_detail_cbv'),
    path('cbv/create/', views.ToolCreateView.as_view(), name='create_tool_cbv'),
]