import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { AuthService } from './auth.service';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root',
})
export class TareaService {
  private apiUrl = 'http://127.0.0.1:8000/api/tareas/';

  constructor(
    private http: HttpClient,
    private auth: AuthService,
  ) {}

  // Manda el id del usuario logueado en el encabezado X-Usuario-Id.
  private opciones() {
    const usuario = this.auth.usuario();
    const headers = usuario ? new HttpHeaders({ 'X-Usuario-Id': String(usuario.id) }) : new HttpHeaders();
    return { headers };
  }

  getTareas(): Observable<any> {
    return this.http.get(this.apiUrl, this.opciones());
  }

  crearTarea(tarea: any): Observable<any> {
    return this.http.post(this.apiUrl, tarea, this.opciones());
  }

  actualizarTarea(id: number, tarea: any): Observable<any> {
    return this.http.put(this.apiUrl + id + '/', tarea, this.opciones());
  }

  borrarTarea(id: number): Observable<any> {
    return this.http.delete(this.apiUrl + id + '/', this.opciones());
  }
}
