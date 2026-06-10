from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Audiovisual, ChatMessage

# Vista principal: lista completa del catálogo
def lista_audiovisuales(request):
    audiovisuales = Audiovisual.objects.all()
    return render(request, "catalogo/lista.html", {"audiovisuales": audiovisuales})

# Vista de detalle: muestra un audiovisual específico

def detalle_audiovisual(request, pk):
    audiovisual = get_object_or_404(Audiovisual, pk=pk)
    return render(request, "catalogo/detalle.html", {"audiovisual": audiovisual})

# Vista de búsqueda avanzada: filtra resultados y reutiliza la misma plantilla

def buscar(request):
    q = request.GET.get("q")
    categoria = request.GET.get("categoria")
    genero = request.GET.get("genero")

    resultados = Audiovisual.objects.all()

    if q:
        resultados = resultados.filter(titulo__icontains=q)
    if categoria:
        resultados = resultados.filter(categoria=categoria)
    if genero:
        resultados = resultados.filter(genero__iexact=genero)

    return render(request, "catalogo/lista.html", {"audiovisuales": resultados})

# Vista de login sencillo para acceder al chat grupal

def login_view(request):
    next_url = request.GET.get("next", reverse('catalogo:chat'))
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        next_url = request.POST.get("next", reverse('catalogo:chat'))
        if username:
            request.session['chat_username'] = username
            return redirect(next_url)
        return render(request, "catalogo/login.html", {
            "error": "Ingrese un nombre de usuario válido.",
            "next": next_url,
        })
    return render(request, "catalogo/login.html", {"next": next_url})

# Vista para cerrar sesión de chat

def logout_view(request):
    request.session.pop('chat_username', None)
    return redirect('catalogo:lista_audiovisuales')

# Vista del chat grupal de series

def chat_view(request):
    username = request.session.get('chat_username')
    if not username:
        return redirect(f"{reverse('catalogo:login')}?next={reverse('catalogo:chat')}")

    if request.method == 'POST':
        message = request.POST.get('message', '').strip()
        if message:
            ChatMessage.objects.create(username=username, message=message)
            return redirect('catalogo:chat')

    mensajes = list(ChatMessage.objects.order_by('-created_at')[:50])[::-1]
    return render(request, "catalogo/chat.html", {
        "mensajes": mensajes,
        "username": username,
    })
