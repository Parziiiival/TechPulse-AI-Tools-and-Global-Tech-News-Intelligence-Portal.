from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.db.models import Q
from .models import News
from .forms import NewsForm


# Function-Based Views (FBV)

def news_list(request):
    """Display list of all published news articles with filtering and search."""
    query = request.GET.get('q')
    tool = request.GET.get('tool')
    status = request.GET.get('status', 'PUBLISHED')
    
    news = News.objects.filter(status=status)
    
    # Search functionality
    if query:
        news = news.filter(
            Q(title__icontains=query) | 
            Q(content__icontains=query) |
            Q(summary__icontains=query)
        )
    
    # Filter by tool
    if tool and tool != '':
        news = news.filter(tool__id=tool)
    
    # Get all tools for dropdown
    from tools.models import Tool
    tools = Tool.objects.all()
    
    context = {
        'news_list': news,
        'query': query,
        'selected_tool': tool,
        'tools': tools,
        'selected_status': status,
    }
    return render(request, 'news/news_list.html', context)


def news_detail(request, pk):
    """Display detailed view of a single news article."""
    article = get_object_or_404(News, pk=pk, status='PUBLISHED')
    related_articles = News.objects.filter(
        tool=article.tool, 
        status='PUBLISHED'
    ).exclude(pk=pk)[:3]
    
    context = {
        'news': article,
        'related_articles': related_articles,
    }
    return render(request, 'news/news_detail.html', context)


def create_news(request):
    """Create a new news article (Function-Based View)."""
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('news:news_list')
    else:
        form = NewsForm()
    
    context = {'form': form}
    return render(request, 'news/news_form.html', context)


# Class-Based Views (CBV)

class NewsListView(ListView):
    """Class-based view for listing news articles."""
    model = News
    template_name = 'news/news_list_cbv.html'
    context_object_name = 'news_list'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = News.objects.filter(status='PUBLISHED')
        
        # Search functionality
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) | 
                Q(content__icontains=query) |
                Q(summary__icontains=query)
            )
        
        # Filter by tool
        tool = self.request.GET.get('tool')
        if tool and tool != '':
            queryset = queryset.filter(tool__id=tool)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        from tools.models import Tool
        context = super().get_context_data(**kwargs)
        context['tools'] = Tool.objects.all()
        context['query'] = self.request.GET.get('q', '')
        context['selected_tool'] = self.request.GET.get('tool', '')
        return context


class NewsDetailView(DetailView):
    """Class-based view for displaying news article details."""
    model = News
    template_name = 'news/news_detail_cbv.html'
    context_object_name = 'news'
    queryset = News.objects.filter(status='PUBLISHED')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_articles'] = News.objects.filter(
            tool=self.object.tool,
            status='PUBLISHED'
        ).exclude(pk=self.object.pk)[:3]
        return context


class NewsCreateView(CreateView):
    """Class-based view for creating new news articles."""
    model = News
    form_class = NewsForm
    template_name = 'news/news_form_cbv.html'
    success_url = reverse_lazy('news:news_list')
    
    def form_valid(self, form):
        return super().form_valid(form)