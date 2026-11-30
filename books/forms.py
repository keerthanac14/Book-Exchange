from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    profile_image = forms.ImageField(required=False, help_text="JPG, PNG or WEBP; maximum 2 MB.")

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email

    def clean_profile_image(self):
        image = self.cleaned_data.get("profile_image")
        validate_image(image)
        return image

def validate_image(image):
    if image:
        ext = image.name.rsplit(".", 1)[-1].lower() if "." in image.name else ""
        if ext not in {"jpg", "jpeg", "png", "webp"}:
            raise forms.ValidationError("Only JPG, JPEG, PNG and WEBP images are allowed.")
        if image.size > 2 * 1024 * 1024:
            raise forms.ValidationError("Image must be 2 MB or smaller.")

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("image",)

    def clean_image(self):
        image = self.cleaned_data.get("image")
        validate_image(image)
        return image

from .models import Book, BookRequest
import re

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ("title","author","isbn","edition","copies","status","description")
        widgets = {"description": forms.Textarea(attrs={"rows":4})}
    def clean_isbn(self):
        value = self.cleaned_data["isbn"].replace("-", "").replace(" ", "")
        if not (value.isdigit() and len(value) in (10,13)):
            raise forms.ValidationError("Enter a valid ISBN containing 10 or 13 digits (hyphens/spaces are accepted).")
        # Keep stored ISBN normalized for uniqueness.
        return value
    def clean_edition(self):
        value = self.cleaned_data["edition"]
        if value < 1: raise forms.ValidationError("Edition must be at least 1.")
        return value
    def clean_copies(self):
        value = self.cleaned_data["copies"]
        if value < 1: raise forms.ValidationError("Copy count must be at least 1.")
        return value

class BookRequestForm(forms.ModelForm):
    class Meta:
        model = BookRequest
        fields = ("message",)
        widgets = {"message": forms.Textarea(attrs={"rows":3, "placeholder":"Tell the owner why you would like to borrow or exchange this book."})}
