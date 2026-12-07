import { ChangeDetectorRef, Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { AuthService } from '../../../auth.service';

@Component({
  selector: 'app-registro',
  imports: [FormsModule, RouterLink],
  templateUrl: './registro.html',
})
export class Registro {
  usuario = '';
  nombre = '';
  email = '';
  contrasena = '';
  error = '';
  enviando = false;

  constructor(
    private auth: AuthService,
    private router: Router,
    private cd: ChangeDetectorRef,
  ) {}

  registrar(): void {
    if (this.enviando) {
      return;
    }
    this.enviando = true;
    this.error = '';
    this.auth
      .registrar({
        usuario: this.usuario,
        nombre: this.nombre,
        email: this.email,
        contrasena: this.contrasena,
      })
      .subscribe({
        next: () => this.router.navigate(['/tareas']),
        error: (err) => {
          const detail = err.error?.detail;
          this.error = Array.isArray(detail) ? detail[0] : detail || 'No se pudo crear la cuenta.';
          this.enviando = false;
          this.cd.detectChanges();
        },
      });
  }
}
