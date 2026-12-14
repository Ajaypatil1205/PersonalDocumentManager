from .models import Document
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, DocumentForm
from datetime import date


def register_view(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('dashboard')

        else:
            print("REGISTRATION ERRORS:", form.errors)

    else:

        form = RegisterForm()

    return render(request, 'document/register.htm', {'form': form})


def login_view(request):

    if request.method == 'POST':

        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('dashboard')

    else:

        form = AuthenticationForm()

    return render(request, 'document/login.htm', {'form': form})

def logout_view(request):

    logout(request)

    return redirect('login')


@login_required(login_url='login')
def dashboard(request):

    query = request.GET.get('search')
    category = request.GET.get('category')

    documents = Document.objects.filter(
        user=request.user
    ).order_by('-upload_date')

    if query:
        documents = documents.filter(title__icontains=query)

    if category:
        documents = documents.filter(category=category)

    total_documents = Document.objects.filter(
        user=request.user
    ).count()

    return render(
        request,
        'document/dashboard.htm',
        {
            'documents': documents,
            'query': query,
            'category': category,
            'total_documents': total_documents,
            'today': date.today()
        }
    )

@login_required(login_url='login')
def upload_document(request):

    if request.method == 'POST':

        form = DocumentForm(request.POST, request.FILES)

        if form.is_valid():

            document = form.save(commit=False)

            document.user = request.user

            document.save()

            return redirect('dashboard')

    else:

        form = DocumentForm()

    return render(request, 'document/upload.htm', {'form': form})

@login_required(login_url='login')
def delete_document(request,id):

    document = Document.objects.get(id=id, user=request.user)

    if request.method == 'POST':

        document.file.delete()

        document.delete()

        return redirect ('dashboard')

@login_required(login_url='login')
def edit_document(request, id):

    document = Document.objects.get(id=id, user=request.user)

    if request.method == 'POST':

        form = DocumentForm(request.POST, request.FILES, instance=document)

        if form.is_valid():

            form.save()

            return redirect('dashboard')

    else:

        form = DocumentForm(instance=document)

    return render(request, 'document/edit.htm', {'form': form})