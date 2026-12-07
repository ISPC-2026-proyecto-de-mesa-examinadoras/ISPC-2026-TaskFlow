import { ChangeDetectorRef, Component } from '@angular/core';
import { CurrencyPipe } from '@angular/common';
import { Router, RouterLink } from '@angular/router';
import { AuthService } from '../../auth.service';
import { CarritoService } from '../../carrito.service';
import { ProductoService } from '../../producto.service';

@Component({
  selector: 'app-carrito',
  imports: [CurrencyPipe, RouterLink],
  templateUrl: './carrito.html',
})
export class Carrito {
  error = '';

  constructor(
    public carrito: CarritoService,
    private productoService: ProductoService,
    public auth: AuthService,
    private router: Router,
    private cd: ChangeDetectorRef,
  ) {}

  quitar(id: number): void {
    this.carrito.quitar(id);
  }

  comprar(): void {
    const usuario = this.auth.usuario();
    if (!usuario) {
      this.error = 'Tenés que iniciar sesión para comprar.';
      this.cd.detectChanges();
      return;
    }
    this.error = '';
    this.productoService
      .comprar({
        usuario_id: usuario.id,
        items: this.carrito.items().map((item) => ({
          producto: item.producto.id,
          cantidad: item.cantidad,
        })),
      })
      .subscribe({
        next: (compra) => {
          this.carrito.vaciar();
          this.router.navigate(['/compra', compra.id]);
        },
        error: (err) => {
          const detail = err.error?.detail;
          this.error = Array.isArray(detail) ? detail[0] : detail || 'No se pudo completar la compra.';
          this.cd.detectChanges();
        },
      });
  }
}
