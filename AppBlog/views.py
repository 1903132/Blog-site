from django.shortcuts import render, HttpResponseRedirect
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView,View,TemplateView
from AppBlog.models import Blog, comment, Like
from django.urls import reverse_lazy, reverse 
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
import uuid

def blog_list(request):
    return render(request, 'AppBLog/blog_list.html')

class createBlog(LoginRequiredMixin, CreateView):
    model = Blog
    fields = ['blog_title', 'blog_content', 'blog_image']
    template_name = 'AppBLog/create_blog.html'
    success_url = reverse_lazy('AppBlog:blog_list')

    def form_valid(self, form):
        blog_object = form.save(commit=False)
        blog_object.author = self.request.user
        title=blog_object.blog_title
        blog_object.slug = title.replace(" ", "-")+ "-" + str(uuid.uuid4())
        blog_object.save()
        return HttpResponseRedirect(reverse('index'))
