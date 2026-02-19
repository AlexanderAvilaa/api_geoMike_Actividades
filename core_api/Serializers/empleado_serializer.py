from admin_geomike.models import Empleado
from rest_framework import  serializers

class EmpleadoSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Empleado
        fields = ['url', 'id', 'nombre_completo', 'puesto', 'fecha_registro']