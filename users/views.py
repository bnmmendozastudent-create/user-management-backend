
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import UserRegistration
from .serializers import UserRegistrationSerializer

@api_view(['GET', 'POST'])
def user_list_create(request):
    """
    List all users or create a new user
    """
    if request.method == 'GET':
        users = UserRegistration.objects.all()
        serializer = UserRegistrationSerializer(users, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def user_detail(request, pk):
    """
    Retrieve, update or delete a user
    """
    try:
        user = UserRegistration.objects.get(pk=pk)
    except UserRegistration.DoesNotExist:
        return Response(
            {'error': 'User not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )
    
    if request.method == 'GET':
        serializer = UserRegistrationSerializer(user)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = UserRegistrationSerializer(user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        user_id = user.id
        user_name = f"{user.first_name} {user.last_name}"
        user.delete()
        return Response(
            {
                'message': 'User deleted successfully',
                'id': user_id,
                'name': user_name
            }, 
            status=status.HTTP_200_OK
        )