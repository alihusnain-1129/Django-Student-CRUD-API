from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Student
from .serializers import StudentSerializer
from django.views.decorators.csrf import csrf_exempt



# READ (List all students)
def student_list(request):
    students = Student.objects.all() #For read I used Student.objects.all() to get all student records from the database.
    return render(request, 'students/student_list.html', {'students': students})


# CREATE
def student_create(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save() #For create I used form.save() method. It will create a new student record in the database based on the form data.
        return redirect('student_list')
    return render(request, 'students/student_form.html', {'form': form})


# UPDATE
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save() #For update I also used form.save() method, it will update the existing record instead of creating a new one.
        return redirect('student_list')
    return render(request, 'students/student_form.html', {'form': form})


# DELETE
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete() #For delete I used student.delete() method, it will remove the student record from the database.
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})

@csrf_exempt
@api_view(['GET', 'POST'])
def student_api_list(request):

    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET', 'PUT', 'DELETE'])
def student_api_detail(request, pk):

    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)