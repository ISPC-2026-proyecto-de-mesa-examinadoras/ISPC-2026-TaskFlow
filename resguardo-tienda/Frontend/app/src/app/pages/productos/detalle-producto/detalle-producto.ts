import { ChangeDetectorRef, Component, OnInit } from '@angular/core';
import { CurrencyPipe } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute, Router, RouterLink } from '@angular/router';
import { ProductoService } from '../../../producto.service';
import { CarritoService } from '../../../carrito.service';
import { IMAGENES_PRODUCTO } from '../../../imagenes';

@Component({
  selector: 'app-detalle-producto',
  imports: [RouterLink, CurrencyPipe, FormsModule],
  templateUrl: './detalle-producto.html',
})
export class DetalleProducto implements OnInit {
  producto: any = null;
  error = '';
  editando = false;
  imagenes = IMAGENES_PRODUCTO;

  constructor(
    private route: ActivatedRoute,
    private productoService: ProductoService,
    public carrito: CarritoService,
    private router: Router,
    private cd: ChangeDetectorRef,
  ) {}

  ngOnInit(): void {
    const id = Number(this.route.snapshot.paramMap.get('id'));
    this.productoService.getProducto(id).subscribe({
      next: (data) => {
        this.producto = data;
        this.cd.detectChanges();
      },
      error: () => {
        this.error = 'No se encontró el producto.';
        this.cd.detectChanges();
      },
    });
  }

  agregar(): void {
    this.carrito.agregar(this.producto);
  }

  empezarEdicion(): void {
    this.editando = true;
    this.cd.detectChanges();
  }

  elegirImagen(ruta: string): void {
    this.producto.imagen = ruta;
    this.cd.detectChanges();
  }

  cancelar(): void {
    this.editando = false;
    this.ngOnInit();
  }

  guardar(): void {
    this.productoService.actualizarProducto(this.producto.id, this.producto).subscribe({
      next: (data) => {
        this.producto = data;
        this.editando = false;
        this.cd.detectChanges();
      },
      error: () => {
        this.error = 'No se pudo modificar el producto.';
        this.cd.detectChanges();
      },
    });
  }

  borrar(): void {
    this.productoService.borrarProducto(this.producto.id).subscribe({
      next: () => this.router.navigate(['/productos']),
      error: () => {
        this.error = 'No se pudo borrar el producto.';
        this.cd.detectChanges();
      },
    });
  }
}
