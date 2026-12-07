import { ChangeDetectorRef, Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { AuthService } from '../../../auth.service';

@Component({
  selector: 'app-login',
  imports: [FormsModule, RouterLink],
  templateUrl: './login.html',
})
export class Login {
  usuario = '';
  contrasena = '';
  error = '';

  constructor(
    private auth: AuthService,
    private router: Router,
    private cd: ChangeDetectorRef,
  ) {}

  ingresar(): void {
    this.auth.login(this.usuario, this.contrasena).subscribe({
      next: () => this.router.navigate(['/home']),
      error: () => {
        this.error = 'Usuario o contraseña incorrectos.';
        this.cd.detectChanges();
      },
    });
  }
}
