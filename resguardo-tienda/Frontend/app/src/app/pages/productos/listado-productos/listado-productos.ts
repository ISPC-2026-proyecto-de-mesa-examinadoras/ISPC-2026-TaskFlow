import { ChangeDetectorRef, Component, OnInit } from '@angular/core';
import { CurrencyPipe } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterLink } from '@angular/router';
import { ProductoService } from '../../../producto.service';
import { CarritoService } from '../../../carrito.service';
import { AuthService } from '../../../auth.service';
import { IMAGENES_PRODUCTO } from '../../../imagenes';

@Component({
  selector: 'app-listado-productos',
  imports: [RouterLink, CurrencyPipe, FormsModule],
  templateUrl: './listado-productos.html',
})
export class ListadoProductos implements OnInit {
  productos: any[] = [];
  nombre = '';
  descripcion = '';
  precio: number | null = null;
  stock: number | null = null;
  categoria = '';
  imagen = IMAGENES_PRODUCTO[0].ruta;
  imagenes = IMAGENES_PRODUCTO;
  error = '';

  constructor(
    private productoService: ProductoService,
    public carrito: CarritoService,
    public auth: AuthService,
    private cd: ChangeDetectorRef,
  ) {}

  ngOnInit(): void {
    this.cargar();
  }

  cargar(): void {
    this.productoService.getProductos().subscribe({
      next: (data) => {
        this.productos = data;
        this.error = '';
        this.cd.detectChanges();
      },
      error: () => {
        this.error = 'No se pudo cargar la tienda. Revisá que el backend esté en el puerto 8000.';
        this.cd.detectChanges();
      },
    });
  }

  crear(): void {
    this.productoService
      .crearProducto({
        nombre: this.nombre,
        descripcion: this.descripcion,
        precio: this.precio,
        stock: this.stock,
        categoria: this.categoria,
        imagen: this.imagen,
      })
      .subscribe({
        next: () => {
          this.nombre = '';
          this.descripcion = '';
          this.precio = null;
          this.stock = null;
          this.categoria = '';
          this.imagen = IMAGENES_PRODUCTO[0].ruta;
          this.cargar();
        },
        error: () => {
          this.error = 'No se pudo crear el producto.';
          this.cd.detectChanges();
        },
      });
  }

  elegirImagen(ruta: string): void {
    this.imagen = ruta;
  }

  agregar(producto: any): void {
    this.carrito.agregar(producto);
  }

  borrar(producto: any): void {
    this.productoService.borrarProducto(producto.id).subscribe({
      next: () => this.cargar(),
      error: (err) => {
        const detail = err.error?.detail;
        this.error = Array.isArray(detail) ? detail[0] : detail || 'No se pudo borrar el producto.';
        this.cd.detectChanges();
      },
    });
  }
}
