from rest_framework import serializers
from crudApiApp.models import *

class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model=StudentModel
        fields='__all__'
        