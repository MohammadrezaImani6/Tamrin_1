from django.shortcuts import render, get_object_or_404
from .models import Post


def blog(request):
    posts = Post.objects.filter(status=True)
    contex = {"posts": posts}
    return render(request, "blog/blog.html", contex)


def blog_details(request, pid):
    post = get_object_or_404(Post, pk=pid)
    posts = Post.objects.all()[:4]
    related_post = Post.objects.order_by("-id")[:3]
    contex = {"post": post, "posts": posts, "related_post": related_post}
    return render(request, "blog/blog-details.html", contex)
