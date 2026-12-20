from django.shortcuts import render, get_object_or_404
from .models import Post


def blog(request):
    posts = Post.objects.filter(status=True)
    contex = {"posts": posts}
    return render(request, "blog/blog.html", contex)


def blog_details(request, pid):
    post = get_object_or_404(Post, pk=pid)
    contex = {"post": post}
    return render(request, "blog/blog-details.html", contex)
