from django.urls import path

from .views import *

urlpatterns = [

    path(
        '',
        ProductListView.as_view(),
        name='product_list'
    ),

    path(
        'login/',
        CustomLoginView.as_view(),
        name='login'
    ),

    path(
        'logout/',
        CustomLogoutView.as_view(),
        name='logout'
    ),

    path(
        'register/',
        RegisterView.as_view(),
        name='register'
    ),

    path(
        'contact/',
        ContactTemplateView.as_view(),
        name='contact'
    ),

    path(
        'add/',
        ProductCreateView.as_view(),
        name='product_add'
    ),

    path(
        'update/<int:pk>/',
        ProductUpdateView.as_view(),
        name='product_update'
    ),

    path(
        'delete/<int:pk>/',
        ProductDeleteView.as_view(),
        name='product_delete'
    ),

    path(
        'add-category/',
        CategoryCreateView.as_view(),
        name='add_category'
    ),

    path(
        'cart/<int:product_id>/',
        DeliveryCreateView.as_view(),
        name='add_to_cart'
    ),

    path(
        'api/delivery/',
        DeliveryApiView.as_view(),
        name='delivery_api'
    ),
    path(
    'update-category/<int:pk>/',
    CategoryUpdateView.as_view(),
    name='update_category'
        ),

   path(
    'delete-category/<int:pk>/',
    CategoryDeleteView.as_view(),
    name='delete_category'
       ),

    path(
    'categories/',
    CategoryListView.as_view(),
    name='category_list'
        ),  

    path(
    'deliveries/',
    DeliveryListView.as_view(),
    name='delivery_list'
        ),

    path(
    'update-delivery/<int:pk>/',
    DeliveryUpdateView.as_view(),
    name='update_delivery'
        ),

    path(
    'delete-delivery/<int:pk>/',
    DeliveryDeleteView.as_view(),
    name='delete_delivery'
       ),     
]