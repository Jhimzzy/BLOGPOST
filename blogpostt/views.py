from django.shortcuts import render, get_object_or_404, redirect
from .models import blogpostt
from .forms import blogposttForm, blogcommentForm
# Create your views here.
def blog_list(request):
    posts = blogpostt.objects.all().order_by("-date")
    return render(request, "blogpostt/list.html", {"posts":posts})

def blog_detail(request, pk):
    post = get_object_or_404(blogpostt, pk=pk)
    comments = post.comments.all()

    if request.method == "POST":
        comment_Form = blogcommentForm(request.POST)
        if comment_Form.is_valid():
            comment = comment_Form.save(commit=False)
            comment.blogpostt = post
            comment.save()
            return redirect("blog_detail", pk=blogpostt.pk)
    else:
        comment_Form = blogcommentForm()

    return render(request, "blogpostt/main.html", {
        "post": post,
        "comments": comments,
        "comment_form": comment_Form
    })



#def blog_detail(request, pk):
#    post = get_object_or_404(blogpostt, pk=pk)
  #  blogcomment = post.blogcomment.all()

def blog_create(request):
    if request.method == "POST":
        form = blogposttForm(request.POST)
        if form.is_valid():
            form.save()
            #post = form.save()
            #return redirect("post_detail", pk=post.pk)
    else:
        form = blogposttForm()
    return render(request, "blogpostt/blogform.html", {"form": form, 'tittle': 'create'})

def blog_update(request, pk):
    blogpostt = get_object_or_404(blogpostt, pk=pk)
    if request.method == "POST":
        form = blogposttForm(request.POST, instance=blogpostt)
        if form.is_valid():
            form.save()
            #return redirect("post_detail", pk=post.pk)
    else:
        form = blogposttForm(instance=blogpostt)
    return render(request, "blog/blogform.html", {"form": form, 'tittle': 'update'})

def blog_delete(request, pk):
    blogpostt = get_object_or_404(blogpostt, pk=pk)
    if request.method == "POST":
        blogpostt.delete()
        return redirect("blog_list")
    return render(request, "blogpostt/blogdelete.html", {"blogpostt": blogpostt})




