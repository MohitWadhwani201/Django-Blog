from django.shortcuts import render, redirect
from django.contrib import messages
from student.models import User, BlogPost
from student.forms import RegistrationForm, BlogForm, LoginForm


# 🔹 Show all users (instead of Profile)
def all_data(request):
    users = User.objects.all()
    return render(request, 'student/home.html', {'showstu': users})


# 🔹 Blog homepage
def blog(request):
    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request, 'student/bloghome.html', {'posts': posts})


# 🔹 Create Blog Post
def getstarted(request):
    form = BlogForm()

    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)

        if form.is_valid():
            BlogPost.objects.create(
                title=form.cleaned_data['blog_title'],
                content=form.cleaned_data['blog_description'],
                video=form.cleaned_data['blog_video'],
                author_name=request.session.get('username', 'Anonymous')
            )
            messages.success(request, "Your blog post has been created!")
            return redirect('blog')

    return render(request, 'student/getstart.html', {'form': form})


# 🔹 Register User
def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Your account has been created! Please log in.")
            return redirect('loginpage')
    else:
        form = RegistrationForm()

    return render(request, 'student/register.html', {'RegistrationForm': form})


# 🔹 Login User
def login(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            try:
                user = User.objects.get(username=username)
            except User.DoesNotExist:
                messages.error(request, "Username not found.")
                return render(request, 'student/loginpage.html', {'form': form})

            if user.password == password:
                request.session['user_id'] = user.id
                request.session['username'] = user.username

                messages.success(request, f"Welcome back, {user.firstname}!")
                return redirect('blog')
            else:
                messages.error(request, "Incorrect password.")

    else:
        form = LoginForm()

    return render(request, 'student/loginpage.html', {'form': form})


# 🔹 Logout User
def logout(request):
    if 'username' in request.session:
        request.session.flush()
    else:
        messages.info(request, "You are not logged in.")

    return redirect('loginpage')


# 🔹 Success Page
def success(request):
    return render(request, 'student/success.html')