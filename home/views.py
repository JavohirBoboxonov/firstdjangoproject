from django.shortcuts import render, redirect, get_object_or_404
from django.template.loader import render_to_string

from .models import Laptop

def home(request):
    data = Laptop.objects.all()
    context = {
        'data': data
    }
    return render(request, 'index.html', context)

def detail(request, laptop_id):
    laptop = Laptop.objects.get(id=laptop_id)
    return render(request, 'detail.html', {'laptop': laptop})

def create_laptop(request):
    if request.method == 'POST':
        brand = request.POST['brand']
        title = request.POST['title']
        cpu = request.POST['cpu']
        memory = request.POST['memory']
        gpu = request.POST['gpu']
        storage = request.POST['storage']
        price = request.POST['price']

        data = Laptop.objects.create(
            brand=brand,
            title=title,
            cpu=cpu,
            memory=memory,
            gpu=gpu,
            storage=storage,
            price=price
        )
        data.save()
        return redirect('home')
    return render(request, 'create_laptop.html')

def delete_laptop(request, laptop_id):
    laptop = get_object_or_404(Laptop, id=laptop_id)

    if request.method == "POST":
        laptop.delete()
        return redirect('home')

    return redirect('detail', laptop_id=laptop_id)