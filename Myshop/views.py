# "from django.shortcuts import (
#     render,
#     redirect,
#     get_object_or_404
# )

# from django.contrib.auth.decorators import login_required

# from django.contrib.auth.forms import UserCreationForm

# from django.contrib.auth import (
#     login,
#     logout
# )

# from django.contrib.auth.views import (
#     LoginView,
#     LogoutView
# )

# from django.contrib.auth.mixins import LoginRequiredMixin

# from django.urls import reverse_lazy

# from django.views.generic import (
#     ListView,
#     CreateView,
#     UpdateView,
#     DeleteView,
#     TemplateView
# )

# from rest_framework.generics import ListAPIView

# from rest_framework.decorators import api_view

# from rest_framework.response import Response

# from .models import (
#     Product,
#     Delivery,
#     Category
# )

# from .forms import (
#     ProductForm,
#     DeliveryForm
# )

# from .serializers import DeliverySerializer

# # =====================================================
# # FUNCTION BASED VIEWS
# # =====================================================

# # =====================================================
# # PRODUCT LIST FUNCTION VIEW
# # =====================================================

# def product_list(request):

#     products = Product.objects.all()

#     return render(
#         request,
#         'shop/product_list.html',
#         {
#             'products': products
#         }
#     )

# # =====================================================
# # PRODUCT CREATE FUNCTION VIEW
# # =====================================================

# @login_required(login_url='/login/')
# def product_create(request):

#     if request.method == 'POST':

#         form = ProductForm(
#             request.POST,
#             request.FILES
#         )

#         if form.is_valid():

#             product = form.save(commit=False)

#             product.user = request.user

#             product.save()

#             return redirect('/')

#     else:

#         form = ProductForm()

#     return render(
#         request,
#         'shop/product_form.html',
#         {
#             'form': form
#         }
#     )

# # =====================================================
# # PRODUCT UPDATE FUNCTION VIEW
# # =====================================================

# @login_required(login_url='/login/')
# def product_update(request, pk):

#     product = get_object_or_404(
#         Product,
#         id=pk
#     )

#     if request.method == 'POST':

#         form = ProductForm(
#             request.POST,
#             request.FILES,
#             instance=product
#         )

#         if form.is_valid():

#             form.save()

#             return redirect('/')

#     else:

#         form = ProductForm(
#             instance=product
#         )

#     return render(
#         request,
#         'shop/product_form.html',
#         {
#             'form': form
#         }
#     )

# # =====================================================
# # PRODUCT DELETE FUNCTION VIEW
# # =====================================================

# @login_required(login_url='/login/')
# def product_delete(request, pk):

#     product = get_object_or_404(
#         Product,
#         id=pk
#     )

#     if request.method == 'POST':

#         product.delete()

#         return redirect('/')

#     return render(
#         request,
#         'shop/product_confirm_delete.html',
#         {
#             'product': product
#         }
#     )

# # =====================================================
# # REGISTER FUNCTION VIEW
# # =====================================================

# def register_view(request):

#     if request.method == 'POST':

#         form = UserCreationForm(
#             request.POST
#         )

#         if form.is_valid():

#             user = form.save()

#             login(
#                 request,
#                 user
#             )

#             return redirect('/')

#     else:

#         form = UserCreationForm()

#     return render(
#         request,
#         'shop/register.html',
#         {
#             'form': form
#         }
#     )

# # =====================================================
# # LOGIN FUNCTION VIEW
# # =====================================================

# def login_view(request):

#     return render(
#         request,
#         'shop/login.html'
#     )

# # =====================================================
# # LOGOUT FUNCTION VIEW
# # =====================================================

# def logout_view(request):

#     logout(request)

#     return redirect('/login/')

# # =====================================================
# # CONTACT FUNCTION VIEW
# # =====================================================

# def contact_view(request):

#     return render(
#         request,
#         'shop/contact.html'
#     )

# # =====================================================
# # CATEGORY CREATE FUNCTION VIEW
# # =====================================================

# @login_required(login_url='/login/')
# def category_create(request):

#     if request.method == 'POST':

#         name = request.POST.get('name')

#         Category.objects.create(
#             name=name
#         )

#         return redirect('/add-category/')

#     categories = Category.objects.all()

#     return render(
#         request,
#         'shop/category_form.html',
#         {
#             'categories': categories
#         }
#     )

# # =====================================================
# # CATEGORY UPDATE FUNCTION VIEW
# # =====================================================

# @login_required(login_url='/login/')
# def category_update(request, pk):

#     category = get_object_or_404(
#         Category,
#         id=pk
#     )

#     if request.method == 'POST':

#         category.name = request.POST.get('name')

#         category.save()

#         return redirect('/categories/')

#     return render(
#         request,
#         'shop/category_form.html',
#         {
#             'category': category
#         }
#     )

# # =====================================================
# # CATEGORY DELETE FUNCTION VIEW
# # =====================================================

# @login_required(login_url='/login/')
# def category_delete(request, pk):

#     category = get_object_or_404(
#         Category,
#         id=pk
#     )

#     if request.method == 'POST':

#         category.delete()

#         return redirect('/categories/')

#     return render(
#         request,
#         'shop/category_confirm_delete.html',
#         {
#             'category': category
#         }
#     )

# # =====================================================
# # DELIVERY LIST FUNCTION VIEW
# # =====================================================

# @login_required(login_url='/login/')
# def delivery_list(request):

#     deliveries = Delivery.objects.all()

#     return render(
#         request,
#         'shop/delivery_list.html',
#         {
#             'deliveries': deliveries
#         }
#     )

# # =====================================================
# # DELIVERY CREATE FUNCTION VIEW
# # =====================================================

# @login_required(login_url='/login/')
# def delivery_create(request, product_id):

#     product = get_object_or_404(
#         Product,
#         id=product_id
#     )

#     if request.method == 'POST':

#         form = DeliveryForm(
#             request.POST
#         )

#         if form.is_valid():

#             delivery = form.save(commit=False)

#             delivery.user = request.user

#             delivery.product = product

#             delivery.save()

#             return redirect('/')

#     else:

#         form = DeliveryForm()

#     return render(
#         request,
#         'shop/delivery_form.html',
#         {
#             'form': form,
#             'product': product
#         }
#     )

# # =====================================================
# # DELIVERY UPDATE FUNCTION VIEW
# # =====================================================

# @login_required(login_url='/login/')
# def delivery_update(request, pk):

#     delivery = get_object_or_404(
#         Delivery,
#         id=pk
#     )

#     if request.method == 'POST':

#         form = DeliveryForm(
#             request.POST,
#             instance=delivery
#         )

#         if form.is_valid():

#             form.save()

#             return redirect('/deliveries/')

#     else:

#         form = DeliveryForm(
#             instance=delivery
#         )

#     return render(
#         request,
#         'shop/delivery_form.html',
#         {
#             'form': form
#         }
#     )

# # =====================================================
# # DELIVERY DELETE FUNCTION VIEW
# # =====================================================

# @login_required(login_url='/login/')
# def delivery_delete(request, pk):

#     delivery = get_object_or_404(
#         Delivery,
#         id=pk
#     )

#     if request.method == 'POST':

#         delivery.delete()

#         return redirect('/deliveries/')

#     return render(
#         request,
#         'shop/delivery_confirm_delete.html',
#         {
#             'delivery': delivery
#         }
#     )

# # =====================================================
# # DELIVERY API FUNCTION VIEW
# # =====================================================

# @api_view(['GET'])
# def delivery_api(request):

#     deliveries = Delivery.objects.all()

#     serializer = DeliverySerializer(
#         deliveries,
#         many=True
#     )

#     return Response(
#         serializer.data
#     )"


from django.urls import reverse_lazy

from django.contrib.auth.forms import UserCreationForm

from django.contrib.auth.views import (
    LoginView,
    LogoutView
)

from django.contrib.auth.mixins import LoginRequiredMixin

from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
    TemplateView
)

from django.shortcuts import (
    get_object_or_404,
    redirect
) 

from rest_framework.generics import ListAPIView

from .models import (
    Product,
    Delivery,
    Category
)

from .forms import (
    ProductForm,
    DeliveryForm
)

from .serializers import DeliverySerializer


# =====================================================
# PRODUCTS
# =====================================================

class ProductListView(ListView):

    model = Product

    template_name = 'shop/product_list.html'

    context_object_name = 'products'


# =====================================================
# ADD PRODUCT (ADMIN ONLY)
# =====================================================

class ProductCreateView(LoginRequiredMixin, CreateView):

    model = Product

    form_class = ProductForm

    template_name = 'shop/product_form.html'

    success_url = '/'

    login_url = '/login/'

    def dispatch(self, request, *args, **kwargs):

        if not request.user.is_superuser:

            return redirect('/')

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):

        form.instance.user = self.request.user

        return super().form_valid(form)


# =====================================================
# UPDATE PRODUCT
# =====================================================

class ProductUpdateView(LoginRequiredMixin, UpdateView):

    model = Product

    form_class = ProductForm

    template_name = 'shop/product_form.html'

    success_url = '/'

    login_url = '/login/'


# =====================================================
# DELETE PRODUCT
# =====================================================

class ProductDeleteView(LoginRequiredMixin, DeleteView):

    model = Product

    template_name = 'shop/product_confirm_delete.html'

    success_url = '/'

    login_url = '/login/'


# =====================================================
# LOGIN
# =====================================================

class CustomLoginView(LoginView):

    template_name = 'shop/login.html'


# =====================================================
# LOGOUT
# =====================================================

class CustomLogoutView(LogoutView):

    next_page = '/login/'


# =====================================================
# REGISTER
# =====================================================

class RegisterView(CreateView):

    form_class = UserCreationForm

    template_name = 'shop/register.html'

    success_url = reverse_lazy('login')


# =====================================================
# CONTACT
# =====================================================

class ContactTemplateView(TemplateView):

    template_name = 'shop/contact.html'


# =====================================================
# CATEGORY
# =====================================================

class CategoryCreateView(LoginRequiredMixin, CreateView):

    model = Category

    fields = ['name']

    template_name = 'shop/category_form.html'

    success_url = '/'

    login_url = '/login/'

# =====================================================
# UPDATE CATEGORY
# =====================================================

class CategoryUpdateView(LoginRequiredMixin, UpdateView):

    model = Category

    fields = ['name']

    template_name = 'shop/category_form.html'

    success_url = '/'

    login_url = '/login/'

# =====================================================
# DELETE CATEGORY
# =====================================================

class CategoryDeleteView(LoginRequiredMixin, DeleteView):

    model = Category

    template_name = 'shop/category_confirm_delete.html'

    success_url = '/'

    login_url = '/login/'


# =====================================================
# CATEGORY LIST
# =====================================================

class CategoryListView(LoginRequiredMixin, ListView):

    model = Category

    template_name = 'shop/category_list.html'

    context_object_name = 'categories'

    login_url = '/login/'

# =====================================================
# CATEGORY CREATE
# =====================================================

class CategoryCreateView(LoginRequiredMixin, CreateView):

    model = Category

    fields = ['name']

    template_name = 'shop/category_form.html'

    success_url = '/add-category/'

    login_url = '/login/'


    # إرسال جميع الكاتقوري للواجهة
    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context['categories'] = Category.objects.all()

        return context    

# =====================================================
# ADD TO CART
# =====================================================

class DeliveryCreateView(LoginRequiredMixin, CreateView):

    model = Delivery

    form_class = DeliveryForm

    template_name = 'shop/delivery_form.html'

    success_url = '/'

    login_url = '/login/'

    def dispatch(self, request, *args, **kwargs):

        self.product = get_object_or_404(
            Product,
            id=self.kwargs['product_id']
        )

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):

        form.instance.user = self.request.user

        form.instance.product = self.product

        return super().form_valid(form)

# =====================================================
# DELIVERY LIST
# =====================================================

class DeliveryListView(LoginRequiredMixin, ListView):

    model = Delivery

    template_name = 'shop/delivery_list.html'

    context_object_name = 'deliveries'

    login_url = '/login/'

# =====================================================
# DELIVERY UPDATE
# =====================================================

class DeliveryUpdateView(LoginRequiredMixin, UpdateView):

    model = Delivery

    fields = [
        'customer_name',
        'address',
        'phone'
    ]

    template_name = 'shop/delivery_form.html'

    success_url = '/deliveries/'

    login_url = '/login/'


# =====================================================
# DELIVERY DELETE
# =====================================================

class DeliveryDeleteView(LoginRequiredMixin, DeleteView):

    model = Delivery

    template_name = 'shop/delivery_confirm_delete.html'

    success_url = '/deliveries/'

    login_url = '/login/'
# =====================================================
# API
# =====================================================

class DeliveryApiView(ListAPIView):

    queryset = Delivery.objects.all()

    serializer_class = DeliverySerializer