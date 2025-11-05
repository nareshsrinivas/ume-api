from rest_framework import viewsets
from .models import SampleModel
from .serializers import SampleModelSerializer
from rest_framework.permissions import AllowAny  # change as needed

class SampleModelViewSet(viewsets.ModelViewSet):
    queryset = SampleModel.objects.all()
    serializer_class = SampleModelSerializer
    permission_classes = [AllowAny]  # for testing; change to IsAuthenticated in prod
