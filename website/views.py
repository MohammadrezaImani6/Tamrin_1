from django.shortcuts import render


def index(request):
    return render(request, "website/index.html")


def about(request):
    return render(request, "website/about.html")


def contact(request):
    return render(request, "website/contact.html")


def blog(request):
    return render(request, "blog/blog.html")


def blog_details(request):
    return render(request, "blog/blog-details.html")
