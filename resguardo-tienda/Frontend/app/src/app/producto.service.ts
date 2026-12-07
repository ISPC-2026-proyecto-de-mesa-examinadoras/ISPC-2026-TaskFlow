import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root',
})
export class ProductoService {
  private apiUrl = 'http://127.0.0.1:8000/api/productos/';

  constructor(private http: HttpClient) {}

  getProductos(): Observable<any> {
    return this.http.get(this.apiUrl);
  }

  getProducto(id: number): Observable<any> {
    return this.http.get(this.apiUrl + id + '/');
  }

  crearProducto(producto: any): Observable<any> {
    return this.http.post(this.apiUrl, producto);
  }

  actualizarProducto(id: number, producto: any): Observable<any> {
    return this.http.put(this.apiUrl + id + '/', producto);
  }

  borrarProducto(id: number): Observable<any> {
    return this.http.delete(this.apiUrl + id + '/');
  }

  comprar(datos: any): Observable<any> {
    return this.http.post('http://127.0.0.1:8000/api/compras/', datos);
  }

  getCompra(id: number): Observable<any> {
    return this.http.get('http://127.0.0.1:8000/api/compras/' + id + '/');
  }
}
