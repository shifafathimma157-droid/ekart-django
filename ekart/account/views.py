from django.shortcuts import render,redirect
from django.views import View
from .forms import *
from .forms import RegForm
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.views.generic import TemplateView,FormView,CreateView
from django.urls import reverse_lazy
# Create your views here.


# class HomeView(View):
#     def get(self,request):
#         return render(request,"home.html")

class HomeView(TemplateView):
    template_name="home.html"
    
# class LoginView(View):
#     def get(self,request):
#         form=LoginForm()
#         return render(request,"login.html",{"form":form})  
    # def post(self,request):
    #     form_data=LoginForm(data=request.POST)
    #     if form_data.is_valid():
    #         uname=form_data.cleaned_data.get('username')
    #         pswd=form_data.cleaned_data.get('password')
    #         user=authenticate(request,username=uname,password=pswd)
    #         if user:
    #             login(request,user)
    #             return redirect("cuhome")
    #         else:
    #             messages.error(request,"Invalid Username and password")
    #             return redirect('log')
    #     return render(request,'login.html',{"form":form_data})
    

class LoginView(FormView):
    template_name="login.html"
    form_class=LoginForm 
    def post(self,request):
        form_data=LoginForm(data=request.POST)
        if form_data.is_valid():
            uname=form_data.cleaned_data.get('username')
            pswd=form_data.cleaned_data.get('password')
            user=authenticate(request,username=uname,password=pswd)
            if user:
                login(request,user)
                return redirect("cuhome")
            else:
                messages.error(request,"Invalid Username and password")
                return redirect('log')
        return render(request,'login.html',{"form":form_data})


# class RegView(View):
#     def get(self,request):
#         form=RegForm()
#         return render(request,"register.html",{"form":form})
#     def post(self,request):
#         form_data=RegForm(data=request.POST)
#         if form_data.is_valid():
#             form_data.save()
#             messages.success(request,"Registration Success!")
#             return redirect('log')
#         return render(request,"register.html",{"form":form_data})


class RegView(CreateView):
    template_name="register.html"
    form_class=RegForm
    success_url=reverse_lazy('log')

    def form_valid(self, form):
        messages.success(self.request,"Registration Successfull!")
        return super().form_valid(form)
    


class LogoutView(View):
    def get(slf,request):
        logout(request)
        messages.info(request,"User Logout")
        return redirect('log')