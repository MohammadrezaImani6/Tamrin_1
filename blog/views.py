from django.shortcuts import render
from .models import Post


def blog(request):
    posts = Post.objects.filter(status=True)
    contex = {"posts": posts}
    return render(request, "blog/blog.html", contex)


def blog_details(request):
    return render(request, "blog/blog-details.html")
