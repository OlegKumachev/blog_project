import logging

from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .models import Post, User, Comment

logger = logging.getLogger(__name__)

class UserCreateView(CreateView):
    model = User
    template_name = "users_form.html"
    fields = ["username", "email", "first_name"]
    success_url = reverse_lazy("index")

class UserListView(ListView):
    model = User
    template_name = "index.html"
    context_object_name = "users"

    def get(self, request, *args, **kwargs):
        logger.info("Открыт список пользователей: %s", request.path)
        return super().get(request, *args, **kwargs)

class UserUpdateView(UpdateView):
    model = User
    template_name = "users_form.html"
    success_url = reverse_lazy("index")
    
    fields = ["username", "email", "first_name"]
    
class UserDeleteView(DeleteView):
    model = User
    template_name = "user_confirm_delete.html"
    success_url = reverse_lazy("index")
    

class PostListView(ListView):
    model = Post
    template_name = "post_list.html"
    context_object_name = "posts"

    def get(self, request, *args, **kwargs):
        logger.info("Открыт список постов: %s", request.path)
        return super().get(request, *args, **kwargs)



class PostCreateView(CreateView):
    model = Post
    template_name = "post_form.html"
    success_url = reverse_lazy("post-list")
    fields = "__all__"


class PostUpdateView(UpdateView):
    model = Post
    template_name = "post_form.html"
    success_url = reverse_lazy("post-list")
    fields = "__all__"
    

class PostDeleteView(DeleteView):
    model = Post
    template_name = "post_confirm_delete.html"
    success_url = reverse_lazy("post-list")


class CommentCreateView(CreateView):
    model = Comment
    template_name = "comment_form.html"
    success_url = reverse_lazy("comment-list")
    fields = "__all__"


class CommentListView(ListView):
    model = Comment
    template_name = "comment_list.html"
    context_object_name = "comments"


class CommentUpdateView(UpdateView):
    model = Comment
    template_name = "comment_form.html"
    fields = "__all__"
    success_url = reverse_lazy("comment-list") 


class CommentDeleteView(DeleteView):
    model = Comment
    template_name = "comment_confirm_delete.html"   
    success_url = reverse_lazy("comment-list")