from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Tool
from .forms import ToolForm

# Category choices for filtering
CATEGORY_CHOICES = [
    ('AI', 'Artificial Intelligence'),
    ('ML', 'Machine Learning'),
    ('NLP', 'Natural Language Processing'),
    ('CV', 'Computer Vision'),
    ('DATA', 'Data Analytics'),
    ('OTHER', 'Other'),
]


# Function-Based Views (FBV)

def tool_list(request):
    """Display list of all tools with filtering and search functionality."""
    query = request.GET.get('q')
    category = request.GET.get('category')
    trending = request.GET.get('trending')
    
    tools = Tool.objects.all()
    
    # Search functionality
    if query:
        tools = tools.filter(
            Q(name__icontains=query) | 
            Q(company__icontains=query) |
            Q(description__icontains=query)
        )
    
    # Category filtering
    if category and category != '':
        tools = tools.filter(category=category)
    
    # Trending filter
    if trending:
        tools = tools.filter(is_trending=True)
    
    context = {
        'tools': tools,
        'query': query,
        'selected_category': category,
        'categories': CATEGORY_CHOICES,
    }
    return render(request, 'tools/tool_list.html', context)


def tool_detail(request, pk):
    """Display detailed view of a single tool."""
    tool = get_object_or_404(Tool, pk=pk)
    related_news = tool.news_articles.filter(status='PUBLISHED')
    
    context = {
        'tool': tool,
        'related_news': related_news,
    }
    return render(request, 'tools/tool_detail.html', context)


def create_tool(request):
    """Create a new tool (Function-Based View)."""
    if request.method == 'POST':
        form = ToolForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tools:tool_list')
    else:
        form = ToolForm()
    
    context = {'form': form}
    return render(request, 'tools/tool_form.html', context)


# Class-Based Views (CBV)

class ToolListView(ListView):
    """Class-based view for listing all tools."""
    model = Tool
    template_name = 'tools/tool_list_cbv.html'
    context_object_name = 'tools'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Tool.objects.all()
        
        # Search functionality
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) | 
                Q(company__icontains=query) |
                Q(description__icontains=query)
            )
        
        # Category filtering
        category = self.request.GET.get('category')
        if category and category != '':
            queryset = queryset.filter(category=category)
        
        # Trending filter
        if self.request.GET.get('trending'):
            queryset = queryset.filter(is_trending=True)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = CATEGORY_CHOICES
        context['query'] = self.request.GET.get('q', '')
        context['selected_category'] = self.request.GET.get('category', '')
        return context


class ToolDetailView(DetailView):
    """Class-based view for displaying tool details."""
    model = Tool
    template_name = 'tools/tool_detail_cbv.html'
    context_object_name = 'tool'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_news'] = self.object.news_articles.filter(status='PUBLISHED')
        return context


class ToolCreateView(LoginRequiredMixin, CreateView):
    """Class-based view for creating new tools."""
    model = Tool
    form_class = ToolForm
    template_name = 'tools/tool_form_cbv.html'
    success_url = reverse_lazy('tools:tool_list')
    
    def form_valid(self, form):
        return super().form_valid(form)