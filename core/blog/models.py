from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    category = models.ForeignKey('Category', on_delete=models.SET_NULL, null=True)
    author = models.ForeignKey('accounts.Profile', on_delete=models.CASCADE)
    image = models.ImageField(default='default.png')
    status = models.BooleanField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def get_snippet(self):
        word_list = self.content.split()
        snippet = ' '.join(word_list[:30])

        if len(word_list) > 30:
            snippet += '...'

        return snippet

class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name