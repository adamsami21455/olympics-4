from django.shortcuts import redirect, render
from .models import Zaid
from .forms import ZaidForm
from django.views.generic import  DetailView, UpdateView, DeleteView


def home(request):
    return render(request, 'home.html')

def all_zaids(request):
    zaids = Zaid.objects.all()
    return render(request, 'all-zaids.html',{'all_zaids':zaids})



def zaid_create(request):
    if request.method == 'POST':
        form = ZaidForm(request.POST) # Make a new form and put the request body inside
        if form.is_valid(): # Checks if the form is valid and passes validation
            zaid = form.save() # saves the new author in the database that is in the form
            redirect('/zaids')
        form = ZaidForm()
        return render(request,'zaid_form.html', {'form':form})


class ZaidDetailView(DetailView):
    model = Zaid
    template_name = 'zaid_details.html'
    context_object_name = 'zaid'
    pk_url_kwarg = 'zaid_id'

class ZaidUpdateView(UpdateView):
    model = Zaid
    template_name = 'zaid_form.html'
    form_class = ZaidForm
    success_url = '/zaids/'
    pk_url_kwarg = 'zaid_id'


class ZaidDeleteView(DeleteView):
    model = Zaid
    success_url = '/zaids/'
    pk_url_kwarg = 'zaid_id'

