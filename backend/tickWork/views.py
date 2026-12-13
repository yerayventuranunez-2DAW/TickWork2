from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import (BusquedaAvanzadaUsuarioForm, UsuarioActualizarForm,UsuarioEliminarForm, UsuarioForm,CentroTrabajoForm, CentroTrabajoEliminarForm,BusquedaAvanzadaCentroForm,EmpresaForm, BeaconForm)
from .models import Usuario, CentroTrabajo,Empresa, Beacon
from django.contrib import messages

def index(request):
    return render(request, 'index.html')


def lista_usuarios(request):
    usuarios = Usuario.objects.all()
    return render(request, 'lista_usuario.html', {'usuarios': usuarios})


def crear_usuario(request):

    if request.method == 'POST':
        formulario = UsuarioForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_usuarios')
    else:
        formulario = UsuarioForm()

    return render(request, 'crear_usuario.html', {'formulario': formulario})


def actualizar_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, pk=usuario_id)

    if request.method == 'POST':
        formulario = UsuarioActualizarForm(request.POST, instance=usuario)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_usuarios')
    else:
        formulario = UsuarioActualizarForm(instance=usuario)

    return render(request, 'actualizar_usuario.html',
                  {'formulario': formulario, 'usuario': usuario})


def usuario_eliminar(request, usuario_id):
    usuario = get_object_or_404(Usuario, pk=usuario_id)

    if request.method == 'POST':
        usuario.delete()
        return redirect('lista_usuarios')

    formulario = UsuarioEliminarForm(instance=usuario)
    return render(request, 'eliminar_usuario.html',{'formulario': formulario, 'usuario': usuario})


def buscar_usuarios(request):

    if len(request.GET) > 0:
        formulario = BusquedaAvanzadaUsuarioForm(request.GET)

        if formulario.is_valid():
            usuarios = Usuario.objects.all()
            texto = formulario.cleaned_data.get('texto')
            rol = formulario.cleaned_data.get('rol')

            if texto:
                usuarios = usuarios.filter(
                    Q(nombre__icontains=texto) | Q(apellido1__icontains=texto)
                    | Q(apellido2__icontains=texto) | Q(correo__icontains=texto))
            if rol:
                usuarios = usuarios.filter(rol=rol)

            return render(request, 'lista_usuario.html', {'usuarios': usuarios})
    else:
        formulario = BusquedaAvanzadaUsuarioForm()

    return render(request, 'buscar_usuario.html', {'formulario': formulario})



def lista_centros(request):
    centros = CentroTrabajo.objects.select_related('idEmpresa').all()
    return render(request, 'lista_centro.html', {'centros': centros})


def crear_centro(request):
    if request.method == 'POST':
        formulario = CentroTrabajoForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            return redirect('lista_centros')
    else:
        formulario = CentroTrabajoForm()

    return render(request, 'crear_centro.html', {'formulario': formulario})


def actualizar_centro(request, centro_id):
    centro = get_object_or_404(CentroTrabajo, pk=centro_id)

    if request.method == 'POST':
        formulario = CentroTrabajoForm(request.POST, instance=centro)
        if formulario.is_valid():
            formulario.save()
            return redirect('lista_centros')
    else:
        formulario = CentroTrabajoForm(instance=centro)

    return render(request, 'actualizar_centro.html',
                  {'formulario': formulario, 'centro': centro})


def centro_eliminar(request, centro_id):
    centro = get_object_or_404(CentroTrabajo, pk=centro_id)

    if request.method == 'POST':
        centro.delete()
        return redirect('lista_centros')

    formulario = CentroTrabajoEliminarForm(instance=centro)
    return render(request, 'eliminar_centro.html',
                  {'formulario': formulario, 'centro': centro})


def buscar_centros(request):
    if len(request.GET) > 0:
        formulario = BusquedaAvanzadaCentroForm(request.GET)

        if formulario.is_valid():
            centros = CentroTrabajo.objects.select_related('idEmpresa').all()
            texto = formulario.cleaned_data.get('texto')
            empresa = formulario.cleaned_data.get('empresa')

            if texto:
                centros = centros.filter(
                    Q(nombre__icontains=texto) | Q(direccion__icontains=texto))
            if empresa:
                centros = centros.filter(idEmpresa=empresa)

            return render(request, 'lista_centro.html', {'centros': centros})
    else:
        formulario = BusquedaAvanzadaCentroForm()

    return render(request, 'buscar_centro.html', {'formulario': formulario})

def index(request):
    return render(request, 'index.html')


def lista_empresas(request):
    empresas = Empresa.objects.all().order_by('nombre')
    return render(request, 'lista_empresas.html', {'empresas': empresas})

def crear_empresa(request):
    if request.method == 'POST':
        formulario = EmpresaForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Empresa creada correctamente')
            return redirect('index')
    else:
        formulario = EmpresaForm()
    return render(request, 'crear_empresa.html', {'formulario': formulario})


def editar_empresa(request, empresa_id):
    empresa = get_object_or_404(Empresa, pk=empresa_id)
    if request.method == 'POST':
        formulario = EmpresaForm(request.POST, instance=empresa)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Empresa actualizada correctamente')
            return redirect('index')
    else:
        formulario = EmpresaForm(instance=empresa)
    return render(request, 'editar_empresa.html', {
        'formulario': formulario,
        'empresa': empresa,
    })

def eliminar_empresa(request, empresa_id=None):
    if empresa_id is not None:
        empresa = get_object_or_404(Empresa, id=empresa_id)
        empresa.delete()
    empresas = Empresa.objects.all().order_by('nombre')
    return render(request, 'eliminar_empresa.html', {'empresas': empresas})


def lista_beacons(request):
    beacons = Beacon.objects.all().order_by('identificador')
    return render(request, 'lista_beacons.html', {'beacons': beacons})


def crear_beacon(request):
    if request.method == 'POST':
        formulario = BeaconForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            return redirect('index')
    else:
        formulario = BeaconForm()
    return render(request, 'crear_beacon.html', {'formulario': formulario})


def editar_beacon(request, beacon_id):
    beacon = get_object_or_404(Beacon, pk=beacon_id)
    if request.method == 'POST':
        formulario = BeaconForm(request.POST, instance=beacon)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Beacon actualizado correctamente')
            return redirect('lista_beacons')
    else:

        formulario = BeaconForm(instance=beacon, initial={'idUsuario': beacon.idUsuario_id})    
    return render(request, 'editar_beacon.html', {
        'formulario': formulario,
        'beacon': beacon,
    })


def eliminar_beacon(request, beacon_id=None):
    if beacon_id is not None:
        beacon = get_object_or_404(Beacon, id=beacon_id)
        beacon.delete()
    beacons = Beacon.objects.all().order_by('identificador')
    return render(request, 'eliminar_beacon.html', {'beacons': beacons})