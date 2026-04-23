from django.contrib import admin
from .models import Contact,Tags,Author,Article
# Register your models here.
admin.site.register(Contact)
admin.site.register(Tags)
admin.site.register(Author)
admin.site.register(Article)