from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Choice
from .serializers import ChoiceSerializer

@api_view(['GET'])
def choice_list(request):
    choices = Choice.objects.all()
    serializer = ChoiceSerializer(choices, many=True)
    return Response(serializer.data)



