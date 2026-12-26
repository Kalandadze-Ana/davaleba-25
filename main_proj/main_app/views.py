from rest_framework.decorators import api_view
from django.http import JsonResponse
from .models import Person, Product


@api_view(['GET'])
def get_data(request):
    if request.method == 'GET':

        people = Person.objects.all().values(
            'id', 'name', 'age', 'email'
        )

        products = Product.objects.all().values(
            'id', 'name', 'price', 'description'
        )

        data = {
            'people': list(people),
            'products': list(products)
        }

        return JsonResponse(data)