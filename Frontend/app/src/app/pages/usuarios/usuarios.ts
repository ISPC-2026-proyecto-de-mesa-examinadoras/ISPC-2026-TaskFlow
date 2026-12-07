import { ChangeDetectorRef, Component, OnInit } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { RouterLink } from '@angular/router';
import { UsuarioService } from '../../usuario.service';
import { AuthService } from '../../auth.service';

@Component({
  selector: 'app-usuarios',
  imports: [FormsModule, RouterLink],
  templateUrl: './usuarios.html',
})
export class Usuarios implements OnInit {
  usuarios: any[] = [];
  error = '';
  usuario = '';
  nombre = '';
  email = '';
  contrasena = '';
  rol = 2;
  editandoId: number | null = null;

  constructor(
    private usuarioService: UsuarioService,
    public auth: AuthService,
    private cd: ChangeDetectorRef,
  ) {}

  ngOnInit(): void {
    this.cargar();
  }

  cargar(): void {
    this.usuarioService.getUsuarios().subscribe({
      next: (data) => {
        this.usuarios = data;
        this.error = '';
        this.cd.detectChanges();
      },
      error: () => {
        this.error = 'No se pudieron cargar los usuarios.';
        this.cd.detectChanges();
      },
    });
  }

  guardar(): void {
    const datos = {
      usuario: this.usuario,
      nombre: this.nombre,
      email: this.email,
      contrasena: this.contrasena,
      rol: this.rol,
    };
    const pedido =
      this.editandoId === null
        ? this.usuarioService.crearUsuario(datos)
        : this.usuarioService.actualizarUsuario(this.editandoId, datos);
    pedido.subscribe({
      next: () => {
        this.cancelar();
        this.cargar();
      },
      error: (err) => {
        const detail = err.error?.detail;
        this.error = Array.isArray(detail) ? detail[0] : detail || 'No se pudo guardar el usuario.';
        this.cd.detectChanges();
      },
    });
  }

  editar(cuenta: any): void {
    this.editandoId = cuenta.id;
    this.usuario = cuenta.usuario;
    this.nombre = cuenta.nombre;
    this.email = cuenta.email;
    this.contrasena = '';
    this.rol = cuenta.rol;
    this.cd.detectChanges();
  }

  cancelar(): void {
    this.editandoId = null;
    this.usuario = '';
    this.nombre = '';
    this.email = '';
    this.contrasena = '';
    this.rol = 2;
  }

  borrar(cuenta: any): void {
    this.usuarioService.borrarUsuario(cuenta.id).subscribe({
      next: () => this.cargar(),
      error: (err) => {
        const detail = err.error?.detail;
        this.error = Array.isArray(detail) ? detail[0] : detail || 'No se pudo borrar el usuario.';
        this.cd.detectChanges();
      },
    });
  }
}
