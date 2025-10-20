from django.urls import path
from .views import *


urlpatterns=[
    path("customerhome",CustomerHomeView.as_view(),name='cuhome'),
    path("productdetails<int:id>",ProductDetailListView.as_view(),name='prodet'),
    path("addtocart<int:id>",AddToCartView.as_view(),name='addcart'),
    path("productdetailslist",ProductDetailsListview.as_view(),name='prolist'),
    path("productDelete/<int:id>",DeleteItemView.as_view(),name='delitem'),
    path("updateprofile/<int:pk>",UpdateProfileView.as_view(),name='updateprofile'),
]