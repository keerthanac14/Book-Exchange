from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render, redirect
from .forms import SignUpForm, ProfileForm
from .models import Profile

def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, image=form.cleaned_data.get("profile_image"))
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("book_list")
    else:
        form = SignUpForm()
    return render(request, "books/signup.html", {"form": form})

@login_required
def profile(request):
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile_obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile photo updated.")
            return redirect("profile")
    else:
        form = ProfileForm(instance=profile_obj)
    return render(request, "books/profile.html", {"form": form, "profile_obj": profile_obj})

from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404
from django.http import HttpResponseForbidden
from .models import Book, BookRequest
from .forms import BookForm, BookRequestForm

def book_list(request):
    items = Book.objects.all().order_by("title")
    paginator = Paginator(items, 3)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "books/book_list.html", {"page_obj":page_obj})

def book_detail(request, pk):
    item = get_object_or_404(Book, pk=pk)
    form = BookRequestForm()
    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect("login")
        form = BookRequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False); req.book=item; req.requested_by=request.user; req.save()
            messages.success(request, "Your book request has been sent to the listing owner.")
            return redirect("book_detail", pk=item.pk)
    return render(request, "books/book_detail.html", {"book":item, "form":form})

@login_required
def add_book(request):
    form = BookForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        item = form.save(commit=False); item.owner=request.user; item.save()
        messages.success(request, "Book listing created.")
        return redirect("book_detail", pk=item.pk)
    return render(request, "books/book_form.html", {"form":form, "heading":"List a book"})

@login_required
def edit_book(request, pk):
    item = get_object_or_404(Book, pk=pk)
    if not (request.user.is_staff or item.owner == request.user):
        return HttpResponseForbidden("You can only edit your own book listings.")
    form = BookForm(request.POST or None, instance=item)
    if request.method == "POST" and form.is_valid():
        form.save(); messages.success(request, "Book listing updated.")
        return redirect("book_detail", pk=item.pk)
    return render(request, "books/book_form.html", {"form":form, "heading":"Edit book listing"})

@login_required
def delete_book(request, pk):
    item = get_object_or_404(Book, pk=pk)
    if not (request.user.is_staff or item.owner == request.user):
        return HttpResponseForbidden("You can only delete your own book listings.")
    if request.method == "POST":
        item.delete(); messages.success(request, "Book listing deleted.")
        return redirect("book_list")
    return render(request, "books/confirm_delete.html", {"object":item})
