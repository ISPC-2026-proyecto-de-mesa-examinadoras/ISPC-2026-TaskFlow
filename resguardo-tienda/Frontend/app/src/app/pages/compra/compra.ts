import { ChangeDetectorRef, Component, OnInit } from '@angular/core';
import { CurrencyPipe, DatePipe } from '@angular/common';
import { ActivatedRoute, RouterLink } from '@angular/router';
import { ProductoService } from '../../producto.service';

@Component({
  selector: 'app-compra',
  imports: [CurrencyPipe, DatePipe, RouterLink],
  templateUrl: './compra.html',
})
export class Compra implements OnInit {
  compra: any = null;
  error = '';

  constructor(
    private route: ActivatedRoute,
    private productoService: ProductoService,
    private cd: ChangeDetectorRef,
  ) {}

  ngOnInit(): void {
    const id = Number(this.route.snapshot.paramMap.get('id'));
    this.productoService.getCompra(id).subscribe({
      next: (data) => {
        this.compra = data;
        this.cd.detectChanges();
      },
      error: () => {
        this.error = 'No se encontró la compra.';
        this.cd.detectChanges();
      },
    });
  }
}
