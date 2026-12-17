from rest_framework import viewsets

from .models import GymMember
from .Serializer import GymMemberSerializer


class GymMemberViewSet(viewsets.ModelViewSet):
    queryset = GymMember.objects.all()
    serializer_class = GymMemberSerializer
