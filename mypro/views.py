from django.shortcuts import render, get_object_or_404, redirect
from .models import Owner, Pet, Inspection


def index(request):
    pets = Pet.objects.all()
    
    
    search_query = request.GET.get('search', '', '')
    if search_query:
        pets = pets.filter(nickname__icontains=search_query)
        
        
    breed_filter = request.GET.get('breed', '')
    if breed_filter:
        pets = pets.filter(breed__icontains=breed_filter)
        
    sort_by = request.GET.get('sort', 'nickname')
    if sort_by == 'age':
        pets = pets.order_by('age')
    else:
        pets = pets.order_by('nickname')
        
        
    context = {
        'pets': pets,
        'search_query': search_query,
        'breed_filter': breed_filter,
        'sort_by': sort_by,
    }
    return render(request, 'mypro/index.html', context)


def pet_detail(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)
    return render(request, 'mypro/pet_detail.html', {'pet': pet})



def pet_delete(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)
    if request.method == 'POST':
        pet.delete()
        return redirect('index')
    return render(request, 'mypro/pet_delete.html', {'pet': pet})
    
    
def pet_edit(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)
    
    if request.method == 'POST':
        pet.nickname = request.POST.get('nickname') 
        pet.breed = request.POST.get('breed')
        pet.color = request.POST.get('color')
        pet.age = request.POST.get('age')
        pet.save()  
        return redirect('pet_detail', pet_id=pet.id)
    
    return render(request, 'mypro/pet_edit.html', {'pet': pet})

# Create your views here.
