from django.shortcuts import render, redirect
from .models import Application
from .utils import generate_captcha

def list_app(request):
    data = Application.objects.all()
    return render(request, 'application/list.html', {'data': data})


def add_app(request):
    if 'captcha' not in request.session:
        request.session['captcha'] = generate_captcha()

    error = ''

    if request.method == 'POST':
        captcha_input = request.POST.get('captcha_input')

        if not captcha_input:
            error = 'Please enter captcha'
        elif captcha_input != request.session.get('captcha'):
            error = 'Wrong Captcha'
            request.session['captcha'] = generate_captcha()
        else:
            Application.objects.create(
                name=request.POST.get('name'),
                email=request.POST.get('email'),
                roll_no=request.POST.get('roll_no'),
                course=request.POST.get('course'),
            )
            request.session.pop('captcha', None)
            return redirect('list')

    return render(request, 'application/add.html', {
        'captcha': request.session['captcha'],
        'error': error
    })


def edit_app(request, id):
    app = Application.objects.get(id=id)

    if 'captcha' not in request.session:
        request.session['captcha'] = generate_captcha()

    error = ''

    if request.method == 'POST':
        captcha_input = request.POST.get('captcha_input')

        if not captcha_input:
            error = 'Please enter captcha'
        elif captcha_input != request.session.get('captcha'):
            error = 'Wrong Captcha'
            request.session['captcha'] = generate_captcha()
        else:
            app.name = request.POST.get('name')
            app.email = request.POST.get('email')
            app.roll_no = request.POST.get('roll_no')
            app.course = request.POST.get('course')
            app.save()
            request.session.pop('captcha', None)
            return redirect('list')

    return render(request, 'application/edit.html', {
        'app': app,
        'captcha': request.session['captcha'],
        'error': error
    })


def delete_app(request, id):
    Application.objects.get(id=id).delete()
    return redirect('list')