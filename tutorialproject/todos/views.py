from django.http import HttpResponse, HttpRequest, HttpResponseNotAllowed
from django.shortcuts import render, redirect
from .forms import PersonForm, TodoForm
from .models import Todo, Person

# Create your views here.
def hello_world(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Hello World")

def hello_python(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Hello Python")

def hello_html(request: HttpRequest) -> HttpResponse:
    return render(request, 'todos/hello.html')

def hello_path(request: HttpRequest, name: str) -> HttpResponse:
    return HttpResponse(f'Hello {name}')

def add_nums(request: HttpRequest, num1: int, num2: int) -> HttpResponse:
    return HttpResponse(f'Adding {num1} and {num2} together equals {num1 + num2}')

def hello_query(request: HttpRequest) -> HttpResponse:
    return HttpResponse(f'Your query was {request.GET.get("q")}')

def redirect_view(request: HttpRequest) -> HttpResponse:
    return redirect('html')

def post_example(request: HttpRequest) -> HttpResponse:

    if request.method == 'POST':
        name: str|None = request.POST.get('name')
        age: str|None = request.POST.get('age')
        job: str|None = request.POST.get('job')

        return HttpResponse(f'Hello {name}, your age is {age}, and your job is {job}')
    else:
        return HttpResponseNotAllowed(['POST'])

def submit_example(request: HttpRequest) -> HttpResponse:
    return render(request, 'todos/submit.html')

def post_form(request: HttpRequest) -> HttpResponse:

    if request.method == 'POST':
        form = PersonForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data['name']
            age = form.cleaned_data['age']
            job = form.cleaned_data['job']

            return HttpResponse(f'Hello {name}, your age is {age}, and your job is {job}')
    else:
        return HttpResponseNotAllowed(['POST'])

def submit_form(request: HttpRequest) -> HttpResponse:
    form = PersonForm()

    return render(request, 'todos/submit_form.html', { 'form': form })

def template_view(request: HttpRequest) -> HttpResponse:
    context = {
        "name": "Ollie",
        "age": 32,
        "skills": ["SQL", "Python", "PHP", "LangChain", "Pydantic", "Django"],
    }
    return render(request, 'todos/template.html', context=context)


def todos_view(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        form = TodoForm(request.POST)

        if form.is_valid():
            todo = form.save()

    form = TodoForm()
    todos = Todo.objects.all()
    return render(request, 'todos/todos.html', {'form': form, 'todos': todos})

def person_details(request: HttpRequest, person_id: int) -> HttpResponse:
    person = Person.objects.filter(id=person_id).first()
    return render(request, 'todos/person_details.html', {'person': person})

def delete_todo(request: HttpRequest, todo_id: int) -> HttpResponse:
    todo = Todo.objects.filter(id=todo_id).first()
    todo.delete()
    return redirect('todos')

def todo_toggle_done(request: HttpRequest, todo_id: int) -> HttpResponse:
    todo = Todo.objects.filter(id=todo_id).first()
    todo.done = not todo.done
    todo.save()
    return redirect('todos')