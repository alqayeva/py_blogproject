from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
   path('blog/', views.blog, name='blog'),
   path('contact/', views.contact, name='contact'),
   path('confirm_contact/', views.confirm_contact, name='confirm_contact'),
   path("blog_detail/<int:id>/", views.blog_detail, name="blog_detail"),
   path("article_form/", views.article_form, name="article_form"),
   path("edit_article/<int:id>/", views.edit_article, name="edit_article"),
   path("delete_article/<int:pk>/", views.delete_article, name="delete_article"),
]
