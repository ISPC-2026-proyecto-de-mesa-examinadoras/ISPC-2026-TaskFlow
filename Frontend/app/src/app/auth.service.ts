import { Injectable, signal } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, tap } from 'rxjs';

@Injectable({
  providedIn: 'root',
})
export class AuthService {
  private apiUrl = 'http://127.0.0.1:8000/api/login/';
  private clave = 'taskflow_usuario';
  usuario = signal<any>(this.leer());

  constructor(private http: HttpClient) {}

  login(usuario: string, contrasena: string): Observable<any> {
    return this.http.post(this.apiUrl, { usuario, contrasena }).pipe(
      tap((data) => this.guardar(data)),
    );
  }

  registrar(datos: any): Observable<any> {
    return this.http.post('http://127.0.0.1:8000/api/registro/', datos).pipe(
      tap((data) => this.guardar(data)),
    );
  }

  salir(): void {
    localStorage.removeItem(this.clave);
    this.usuario.set(null);
  }

  private guardar(data: any): void {
    localStorage.setItem(this.clave, JSON.stringify(data));
    this.usuario.set(data);
  }

  private leer(): any {
    const guardado = localStorage.getItem(this.clave);
    return guardado ? JSON.parse(guardado) : null;
  }
}
