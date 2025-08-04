from django.shortcuts import render, HttpResponseRedirect
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView,View,TemplateView
from AppBlog.forms import commentForm
from AppBlog.models import Blog, comment, Like
from django.urls import reverse_lazy, reverse 
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
import uuid



class createBlog(LoginRequiredMixin, CreateView):
    model = Blog
    fields = ['blog_title', 'blog_content', 'blog_image']
    template_name = 'AppBLog/create_blog.html'

    def form_valid(self, form):
        blog_object = form.save(commit=False)
        blog_object.author = self.request.user
        title=blog_object.blog_title
        blog_object.slug = title.replace(" ", "-")+ "-" + str(uuid.uuid4())
        blog_object.save()
        return HttpResponseRedirect(reverse('index'))

class blogList(ListView):
    model = Blog
    template_name = 'AppBLog/blog_list.html'
    context_object_name = 'Blog'

@login_required
def blogDetails(request, slug):
    blog = Blog.objects.get(slug=slug)
    form = commentForm(request.POST)
    already_liked = Like.objects.filter(blog=blog, user=request.user)
    if already_liked:
        liked = True
    else:
        liked = False
    if request.method == 'POST':
        if form.is_valid():
            comment_object = form.save(commit=False)
            comment_object.blog = blog
            comment_object.user = request.user
            comment_object.save()
            return HttpResponseRedirect(reverse('AppBlog:blog_details', kwargs={'slug': slug}))
    else:
        form = commentForm()
    return render(request, 'AppBLog/blog_details.html', context={'blog': blog, 'form': form, 'liked': liked})

@login_required
def likeBlog(request,pk):
    blog = Blog.objects.get(pk=pk)
    user = request.user
    already_liked= Like.objects.filter(blog=blog, user=request.user)
    if not already_liked:
        liked_post = Like(blog=blog, user=user)
        liked_post.save()
    return HttpResponseRedirect(reverse('AppBlog:blog_details', kwargs={'slug': blog.slug}))

def unlikeBlog(request,pk):
    blog = Blog.objects.get(pk=pk)
    user = request.user
    already_liked = Like.objects.filter(blog=blog, user=request.user)        
    already_liked.delete()
    return HttpResponseRedirect(reverse('AppBlog:blog_details', kwargs={'slug': blog.slug}))

class MyBlogs(LoginRequiredMixin, ListView):
    model = Blog
    template_name = 'AppBLog/my_blogs.html'
    context_object_name = 'my_blogs'

    
    
class editBlog(LoginRequiredMixin, UpdateView):
    model = Blog
    fields = ['blog_title', 'blog_content', 'blog_image']
    template_name = 'AppBLog/edit_blog.html'
    
    
    def get_success_url(self):
        return reverse_lazy('AppBlog:blog_details', kwargs={'slug': self.object.slug})
   