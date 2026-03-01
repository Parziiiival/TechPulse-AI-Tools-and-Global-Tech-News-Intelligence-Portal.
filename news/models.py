from django.db import models
from django.urls import reverse
from tools.models import Tool

class News(models.Model):
    STATUS_CHOICES = [
        ('DRAFT', 'Draft'),
        ('PUBLISHED', 'Published'),
        ('ARCHIVED', 'Archived'),
    ]
    
    title = models.CharField(max_length=200, unique=True)
    content = models.TextField()
    summary = models.TextField(max_length=500, blank=True)
    tool = models.ForeignKey(Tool, on_delete=models.CASCADE, related_name='news_articles')
    author = models.CharField(max_length=100, default='Admin')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PUBLISHED')
    image = models.ImageField(upload_to='news_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ['-published_at', '-created_at']
        verbose_name_plural = 'News'

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('news:news_detail', kwargs={'pk': self.pk})
