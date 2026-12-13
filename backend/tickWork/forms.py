from datetime import date
from django import forms
from .models import Usuario, CentroTrabajo, Empresa,Beacon
import re
from django.core.exceptions import ValidationError
from django.core.validators import validate_email

class UsuarioForm(forms.ModelForm):
    
    contrasenia = forms.CharField(label="Contraseña", widget=forms.PasswordInput())
    class Meta:
        model = Usuario
        fields = [
            'nombre', 
            'apellido1',
            'apellido2',
            'correo',
            'rol',
            'activo',
            'fecha_alta',
            'idResponsable',
            'idEmpresa'
        ]
        labels = {
            "apellido1": "Primer apellido",
            "apellido2": "Segundo apellido",
            "correo": "Correo electrónico",
            "idEmpresa": "Empresa",
            "idResponsable": "Responsable",
        }
        widgets = {
            "correo": forms.EmailInput()
        }
        
    def clean(self):
        super().clean()
        
        contrasenia = self.cleaned_data.get("contrasenia")
        empresa = self.cleaned_data.get("idEmpresa")
        responsable = self.cleaned_data.get("idResponsable")
        
        if contrasenia and len(contrasenia) < 8:
             self.add_error("contrasenia", "Debe tener al menos 8 caracteres.")

        if responsable:
            if responsable.pk == self.instance.pk:
                self.add_error("idResponsable", "Un usuario no puede ser su propio responsable.")
            elif responsable.rol == "TR":
                self.add_error("idResponsable", "Un trabajador no puede ser responsable.")
            elif responsable.idEmpresa != empresa:
                self.add_error("idResponsable", "El responsable debe ser de la misma empresa.")

        return self.cleaned_data
    
    
    def save(self, commit=True):
        usuario = super().save(commit=False)
        contrasenia = self.cleaned_data.get("contrasenia")
        if contrasenia:
            usuario.set_password(contrasenia)
        if commit:
            usuario.save()
        return usuario

class UsuarioActualizarForm(UsuarioForm):
    # Hereda campos y validaciones; solo la contraseña es opcional

    contrasenia = forms.CharField(label="Contraseña nueva", required=False,
                                  widget=forms.PasswordInput(),
                                  help_text="Déjala vacía para no cambiarla")


class UsuarioEliminarForm(forms.ModelForm):

    class Meta:
        model = Usuario
        fields = [
            'nombre',
            'apellido1',
            'apellido2',
            'correo',
            'rol',
            'idEmpresa',
        ]
        labels = {
            'apellido1': 'Primer apellido',
            'apellido2': 'Segundo apellido',
            'correo': 'Correo electrónico',
            'idEmpresa': 'Empresa',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Solo queremos MOSTRAR los datos, no editarlos
        for campo in self.fields.values():
            campo.disabled = True

class BusquedaAvanzadaUsuarioForm(forms.Form):
    texto = forms.CharField(required=False, label="Nombre, apellidos o correo")
    rol = forms.ChoiceField(choices=[("", "Todos")] + Usuario.ROLES, required=False)

    def clean(self):
        super().clean()

        texto = self.cleaned_data.get("texto")
        rol = self.cleaned_data.get("rol")

        if not texto and not rol:
            self.add_error("texto", "Introduce al menos un valor para buscar.")
        elif texto and len(texto) < 3:
            self.add_error("texto", "Debes introducir al menos 3 caracteres.")

        return self.cleaned_data

class CentroTrabajoForm(forms.ModelForm):

    class Meta:
        model = CentroTrabajo        
        fields = ['nombre', 'direccion', 'idEmpresa']  
        labels = {
            "nombre": "Nombre del centro",
            "direccion": "Dirección",
            "idEmpresa": "Empresa",
        }

        
    def clean(self):
        super().clean()

        nombre = self.cleaned_data.get("nombre")
        empresa = self.cleaned_data.get("idEmpresa")

        if nombre and len(nombre.strip()) < 3:
            self.add_error("nombre", "Debe tener al menos 3 caracteres.")

        # No repetir nombre de centro dentro de la misma empresa
        if nombre and empresa:
            repetidos = CentroTrabajo.objects.filter(
                nombre__iexact=nombre.strip(), idEmpresa=empresa
            ).exclude(pk=self.instance.pk)
            if repetidos.exists():
                self.add_error("nombre", "Ya existe un centro con ese nombre en esta empresa.")

        return self.cleaned_data



class CentroTrabajoEliminarForm(forms.ModelForm):

    class Meta:
        model = CentroTrabajo
        fields = ['nombre', 'direccion', 'idEmpresa']
        labels = {
            "direccion": "Dirección",
            "idEmpresa": "Empresa",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.disabled = True


class BusquedaAvanzadaCentroForm(forms.Form):
    texto = forms.CharField(required=False, label="Nombre o dirección")
    empresa = forms.ModelChoiceField(
        queryset=Empresa.objects.all(), required=False,
        empty_label="Todas", label="Empresa",
    )

    def clean(self):
        super().clean()

        texto = self.cleaned_data.get("texto")
        empresa = self.cleaned_data.get("empresa")

        if not texto and not empresa:
            self.add_error("texto", "Introduce al menos un valor para buscar.")
        elif texto and len(texto) < 3:
            self.add_error("texto", "Debes introducir al menos 3 caracteres.")

        return self.cleaned_data

class EmpresaForm(forms.ModelForm):
    class Meta:
        model = Empresa
        fields = [
            'nombre',
            'cif',
            'correo',
            'telefono',
            'direccion',
            'fecha_alta',
        ]
        labels = {
            'nombre': 'Nombre de la Empresa',
            'cif': 'CIF',
            'correo': 'Correo Electrónico',
            'telefono': 'Teléfono',
            'direccion': 'Dirección',
            'fecha_alta': 'Fecha de alta',
        }
        widgets = {
            'fecha_alta': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'},
            ),
        }

    def clean(self):
        print("CLEAN EJECUTADO")
        super().clean()
        nombre = self.cleaned_data.get('nombre')
        cif = self.cleaned_data.get('cif')
        correo = self.cleaned_data.get('correo')
        telefono = self.cleaned_data.get('telefono')
        direccion = self.cleaned_data.get('direccion')
        fecha_alta = self.cleaned_data.get('fecha_alta')

        # 1. Nombre: mínimo 2 caracteres (sin contar espacios sobrantes)
        if nombre and len(nombre.strip()) < 2:
            self.add_error('nombre', 'El nombre debe tener al menos 2 caracteres')

        # 2. CIF: formato válido (letra + 7 dígitos + control)
        if cif:
            cif = cif.strip().upper()
            if not re.match(r'^[ABCDEFGHJNPQRSUVW]\d{7}[0-9A-J]$', cif):
                self.add_error('cif', 'El CIF no tiene un formato válido')
            else:
                # 3. Comprobamos que no exista otra empresa con ese CIF
                otra_empresa = Empresa.objects.filter(cif=cif).first()
                if (not (otra_empresa is None
                         or (not self.instance is None and otra_empresa.pk == self.instance.pk))):
                    self.add_error('cif', 'Ya existe una empresa con ese CIF')

        # 4. Correo: formato de email válido
        if correo:
            try:
                validate_email(correo.strip())
            except ValidationError:
                self.add_error('correo', 'Introduce un correo electrónico válido')
        
        if telefono and not re.match(r'^(\+34)?[6789]\d{8}$', telefono.replace(' ', '')):
            self.add_error('telefono', 'Introduce un teléfono español válido')
        
        # 5. Fecha de alta: no puede ser futura
        if fecha_alta and fecha_alta > date.today():
            self.add_error('fecha_alta', 'La fecha de alta no puede ser futura')

        # 6. Al menos un dato de contacto: teléfono o dirección
        if not telefono and not direccion:
            self.add_error('telefono', 'Indica al menos un teléfono o una dirección')
            self.add_error('direccion', 'Indica al menos un teléfono o una dirección')

        return self.cleaned_data


class BeaconForm(forms.ModelForm):
    class Meta:
        model = Beacon
        fields = [
            'identificador',
            'fecha_asignacion',
            'estado',
            'activo',
            'idUsuario',
        ]
        labels = {
            'identificador': 'Identificador',
            'fecha_asignacion': 'Fecha de asignación',
            'estado': 'Estado',
            'activo': 'Activo',
            'idUsuario': 'Usuario asignado',
        }
        widgets = {
            'fecha_asignacion': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'},
            ),
        }
 
    def clean(self):
        super().clean()
        identificador = self.cleaned_data.get('identificador')
        fecha_asignacion = self.cleaned_data.get('fecha_asignacion')
        estado = self.cleaned_data.get('estado')
        activo = self.cleaned_data.get('activo')
        usuario = self.cleaned_data.get('idUsuario')
 
        # 1. Identificador: mínimo 3 caracteres (sin contar espacios sobrantes)
        if identificador and len(identificador.strip()) < 3:
            self.add_error('identificador', 'El identificador debe tener al menos 3 caracteres')
 
        # 2. Comprobamos que no exista otro beacon con ese identificador
        if identificador:
            otro_beacon = Beacon.objects.filter(identificador=identificador.strip()).first()
            if (not (otro_beacon is None
                     or (not self.instance is None and otro_beacon.pk == self.instance.pk))):
                self.add_error('identificador', 'Ya existe un beacon con ese identificador')
 
        # 3. Fecha de asignación: no puede ser futura
        if fecha_asignacion and fecha_asignacion > date.today():
            self.add_error('fecha_asignacion', 'La fecha de asignación no puede ser futura')
 
        # 4. Usuario y fecha de asignación deben ir juntos
        if usuario and not fecha_asignacion:
            self.add_error('fecha_asignacion', 'Indica la fecha de asignación del usuario')
        if fecha_asignacion and not usuario:
            self.add_error('idUsuario', 'Indica el usuario al que se asigna el beacon')
 
        # 5. Coherencia entre estado y activo (solo está activo si su estado es "Activo")
        if estado and (estado == 'AC') != activo:
            self.add_error('activo', 'Debe estar marcado como activo solo si el estado es "Activo"')
 
        return self.cleaned_data
 