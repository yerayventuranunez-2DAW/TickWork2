from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('usuarios/', views.lista_usuarios, name='lista_usuarios'),
    path('usuarios/crear/', views.crear_usuario, name='crear_usuario'),
    path('usuarios/editar/<int:usuario_id>/', views.actualizar_usuario, name='actualizar_usuario'),
    path('usuarios/eliminar/<int:usuario_id>/', views.usuario_eliminar, name='usuario_eliminar'),
    path('usuarios/buscar/', views.buscar_usuarios, name='buscar_usuarios'),
    path('centros/', views.lista_centros, name='lista_centros'),
    path('centros/crear/', views.crear_centro, name='crear_centro'),
    path('centros/editar/<int:centro_id>/', views.actualizar_centro, name='actualizar_centro'),
    path('centros/eliminar/<int:centro_id>/', views.centro_eliminar, name='centro_eliminar'),
    path('centros/buscar/', views.buscar_centros, name='buscar_centros'),
    path('empresas/', views.lista_empresas, name='lista_empresas'),
    path('empresas/nueva/', views.crear_empresa, name='crear_empresa'),
    path('empresas/editar/<int:empresa_id>/', views.editar_empresa, name='editar_empresa'),
    path('empresas/eliminar/', views.eliminar_empresa, name='eliminar_empresas'),
    path('empresas/eliminar/<int:empresa_id>/', views.eliminar_empresa, name='eliminar_empresa'),
    path('beacons/', views.lista_beacons, name='lista_beacons'),
    path('beacons/nuevo/', views.crear_beacon, name='crear_beacon'),
    path('beacons/editar/<int:beacon_id>/', views.editar_beacon, name='editar_beacon'),
    path('beacons/eliminar/', views.eliminar_beacon, name='eliminar_beacons'),
    path('beacons/eliminar/<int:beacon_id>/', views.eliminar_beacon, name='eliminar_beacon'),
]