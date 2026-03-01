from django.db import models

class Tool(models.Model):
    CATEGORY_CHOICES = [
        ('AI Chatbot', 'AI Chatbot'),
        ('Image Generation', 'Image Generation'),
        ('Code Assistant', 'Code Assistant'),
        ('Video Generation', 'Video Generation'),
        ('Audio & Music', 'Audio & Music'),
        ('Writing & Content', 'Writing & Content'),
        ('Data & Analytics', 'Data & Analytics'),
        ('Productivity', 'Productivity'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    is_trending = models.BooleanField(default=False)

    def __str__(self):
        return self.name
