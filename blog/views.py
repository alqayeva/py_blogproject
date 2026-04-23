from django.shortcuts import render,redirect,get_object_or_404
from django.core.exceptions import PermissionDenied
from .models import Contact,Tags,Author,Article
from django.core.paginator import Paginator
from .forms import ArticleForm 
# Create your views here.
def blog(request):
    author_username=request.GET.get('author')
    tag_title=request.GET.get('tag')
    authors=Author.objects.all()
    articles = Article.objects.all()
    tags=Tags.objects.all()
    page_number=int(request.GET.get('page',1))
    if author_username:
        articles=articles.filter(author__user__username=author_username)
    if tag_title:
        articles = articles.filter(tags__title=tag_title)
    paginator=Paginator(articles,3)
    page=paginator.page(page_number)
    articles=page.object_list
    return render(request,'blog.html',context={'articles': articles,'authors': authors,'tags': tags,"page":page})

def contact(request):
    return render(request,'contact.html')

def blog_detail(request,id):
    article = Article.objects.get(id=id)
    return render(request,'blog-detail.html',context={'article': article})

def confirm_contact(request):
    if request.method=='GET':
        return render(request, 'contact.html')
    elif request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone_number=request.POST.get('phone_number')
        message=request.POST.get('message')
        contact=Contact(name=name,email=email,phone_number=phone_number,message=message)
        contact.save()
        return redirect('blog:contact')

def edit_article(request,id):
    article=get_object_or_404(Article,id=id)
    if article.author.user != request.user:
        raise PermissionDenied()
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save(request.user.author)
            return redirect('blog:article-list')
        return render (request,'article-form.html',{'form': form})
    else:
        form = ArticleForm(instance=article)
        return render(request, 'article-form.html', {'form': form})

def delete_article(request,pk):
    article=get_object_or_404(Article,pk=pk)
    if article.author.user != request.user:
        raise PermissionDenied()
    article.delete()
    return redirect("blog:blog")





def article_form(request):
    if request.method == "POST":
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user.author
            article.save() 
            form.save_m2m() 
            return redirect("blog:blog")  
    else:
        form = ArticleForm()
    return render(request, "article-form.html", {"form": form})
