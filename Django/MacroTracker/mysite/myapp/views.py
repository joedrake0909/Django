from django.shortcuts import render
from .models import Food, Consume

def index(request):
    if request.method == "POST":
        print('Selected food item',request.POST['food'])
        consumed_food_id = request.POST['food']
        # Passing the id and getting the actual food item from the model
        food = Food.objects.get(id=consumed_food_id)
        # Getting the current logged in user
        user = request.user
        # Creating the consume object and, consuming food
        consume = Consume(user=user, food_consumed=food)
        consume.save()

    foods = Food.objects.all()
    consumed_food = Consume.objects.filter(user=request.user)
    return render(request, "myapp/index.html",{'foods':foods, 'consumed_food':consumed_food})