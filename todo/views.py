
# Through Function Based Views

# from django.shortcuts import render, redirect, get_object_or_404
# from todo.models import Kaam
# from django.contrib.auth import authenticate, login, logout
# from django.contrib.auth.decorators import login_required
# from todo.forms import KaamForm
# from django.contrib import messages

# # Create your views here.
         
# def own_login(request):
#     if request.method == 'POST':
#         username = request.POST.get['username']
#         password = request.POST.get['password']
#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)
#             return redirect('all_tasks')
#         else:
#             messages.error(request, 'invalid username or password')
#     return render(request, 'todo/login.html')

# def own_logout(request):
#     logout(request)
#     return redirect('own_login')

# @login_required
# def all_tasks(request):
#     user_text = Kaam.objects.filter(user=request.user).order_by('-created')
#     contexts = {'kaams': user_text}
#     return render(request, 'todo/task_list.html', contexts)

# @login_required
# def add_tasks(request):
#     form = KaamForm(request.POST and None)
#     if request.method == 'POST' and form.is_valid():
#         new_task = form.save(commit=False)
#         new_task.user = request.user
#         new_task.save()
#         return redirect('all_tasks')
    
#     return render(request, 'todo/tasks_form.html', {'form': form})
    
# @login_required
# def edit_tasks(reuqest, kaam_id):
#     kaam_obj = get_object_or_404(Kaam, id=kaam_id, user=reuqest.user)
#     form = KaamForm(reuqest.POST and None, instance=kaam_obj)
#     if reuqest.method == 'POST' and form.is_valid():
#         form.save()
#         return redirect('all_tasks')
    
#     return render(reuqest, 'todo/task_form.html', {'form': form, 'kaam': kaam_obj})

# @login_required
# def remove_tasks(request, kaam_id):
#     kaam_obj = get_object_or_404(Kaam, id=kaam_id, user=request.user)
#     if request.method == 'POST':
#         kaam_obj.delete()
#         return redirect('all_tasks')
    
#     return render(request, 'todo/task_confirm_delete.html', {'task': kaam_obj})



# Through Class Based Views 

from django.views.generic import ListView, CreateView, UpdateView, DeleteView, View
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import  login, logout
# from django.contrib import messages
from django.urls import reverse_lazy
from django.shortcuts import render, redirect
from .models import Kaam
from .forms import KaamForm

# Authenticate

class OwnLoginView(LoginView):
    template_name = 'todo/login.html'
    success_url = '/todo/login/'

    # def get(self, request):
    #     return render(request, self.template_name)

    # def post(self, request):
    #     username = request.POST.get('username')
    #     password = request.POST.get('password')
    #     user = authenticate(request, username=username, password=password)
    #     if user is not None:
    #         login(request, user)
    #         return redirect('all_tasks')
    #     else:
    #         messages.error(request, 'Invalid username or password')
    #         return render(request, self.template_name)

class OwnLogoutView(LogoutView):
    next_page = reverse_lazy('login')
    
    # success_url = '/todo/login/'
    # def get(self, request):
    #     logout(request)
    #     return redirect('own_login')


# CBV Views

class AllKaamView(LoginRequiredMixin, ListView):
    model = Kaam
    template_name = 'todo/task_list.html'
    context_object_name = 'kaams'
    ordering = ['-created']

    def get_queryset(self):
        return Kaam.objects.filter(user=self.request.user).order_by('-created')


class AddKaamView(LoginRequiredMixin, CreateView):
    model = Kaam
    form_class = KaamForm
    template_name = 'todo/task_form.html'
    success_url = reverse_lazy('all_tasks')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class EditKaamView(LoginRequiredMixin, UpdateView):
    model = Kaam
    form_class = KaamForm
    template_name = 'todo/task_form.html'
    success_url = reverse_lazy('all_tasks')

    def get_queryset(self):
        return Kaam.objects.filter(user=self.request.user)


class RemoveKaamView(LoginRequiredMixin, DeleteView):
    model = Kaam
    template_name = 'todo/task_confirm_delete.html'
    success_url = reverse_lazy('all_tasks')

    def get_queryset(self):
        return Kaam.objects.filter(user=self.request.user)

    