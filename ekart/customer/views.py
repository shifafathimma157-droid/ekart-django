from django.shortcuts import render,redirect
from django.views import View
from django.urls import reverse_lazy
from django.views.generic import TemplateView,ListView,DetailView,DeleteView,UpdateView
from account.models import Product
from django.contrib.auth.models import User
from .models import Cart
from django.contrib import messages
# Create your views here.


# class CustomerHomeView(View):
#     def get(self,request):
            #  product=Product.objects.all()
#         return render(request,"customerhome.html",{"data":product})
    

class CustomerHomeView(ListView):
    template_name="customerhome.html"
    queryset=Product.objects.all()
    context_object_name="data"


class ProductDetailListView(DetailView):
    template_name="product.html"
    queryset=Product.objects.all()
    pk_url_kwarg='id'
    context_object_name="data" 


class AddToCartView(View):
    def get(self,request,**kwargs):
        pid=kwargs.get('id')
        product=Product.objects.get(id=pid)
        user=request.user
        try:
            cart=Cart.objects.get(product=product,user=user)
            print(cart)
            messages.error(request,"Product Already Added To Cart")
            return redirect('prodet',id=pid)
        except Exception as e:
            print(e)
            cart=Cart.objects.create(product=product,user=user)
            messages.success(request,"Product Added To Cart")
            return redirect('cuhome')


class ProductDetailsListview(ListView):
    template_name="productdetails.html"
    queryset=Cart.objects.all()
    context_object_name="data"

    def get_queryset(self):
        qs=self.queryset.filter(user=self.request.user)
        return qs
    

class DeleteItemView(DeleteView):
    template_name="confirmdetail.html"
    model=Cart 
    context_object_name="cartitem"
    success_url=reverse_lazy('prolist')
    pk_url_kwarg='id'   


class UpdateProfileView(UpdateView):
    model=User
    template_name="updateprofile.html"
    success_url=reverse_lazy("cuhome")   
    fields=["first_name","last_name","email"]