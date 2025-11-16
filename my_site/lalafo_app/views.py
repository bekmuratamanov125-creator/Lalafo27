from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from .models import Category,Product
from .forms import Productform

class CategoryListView(ListView):
    queryset = Category.objects.all()
    context_object_name = 'categories'
    template_name = 'category_list.html'

class ProductListView(ListView):
    queryset = Product.objects.all()
    context_object_name = 'products'
    template_name = 'product_list.html'

class ProductCreateView(CreateView):
    model = Product
    form_class = Productform
    template_name = 'product_create.html'
    success_url = reverse_lazy('product_list')



class ProductDetailView(DetailView):
    queryset = Product.objects.all()
    form_class = Productform
    context_object_name = 'product'
    template_name = 'product_detail.html'


class ProductUpdateView(UpdateView):
    queryset = Product.objects.all()
    form_class = Productform
    template_name = 'product_update.html'
    success_url = reverse_lazy('product_list')

class ProductDeleteView(DeleteView):
    queryset = Product.objects.all()
    template_name = 'product_delete.html'
    success_url = reverse_lazy('product_list')














