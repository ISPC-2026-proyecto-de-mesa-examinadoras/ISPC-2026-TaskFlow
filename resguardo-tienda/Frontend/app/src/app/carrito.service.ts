import { Injectable, computed, signal } from '@angular/core';

@Injectable({
  providedIn: 'root',
})
export class CarritoService {
  items = signal<{ producto: any; cantidad: number }[]>([]);
  cantidad = computed(() => this.items().reduce((total, item) => total + item.cantidad, 0));
  total = computed(() =>
    this.items().reduce((total, item) => total + item.cantidad * Number(item.producto.precio), 0),
  );

  agregar(producto: any): void {
    const actual = this.items();
    const existe = actual.find((item) => item.producto.id === producto.id);
    const stock = Number(producto.stock);
    const cantidadNueva = existe ? existe.cantidad + 1 : 1;
    if (cantidadNueva > stock) {
      return;
    }
    if (existe) {
      this.items.set(
        actual.map((item) =>
          item.producto.id === producto.id ? { ...item, cantidad: item.cantidad + 1 } : item,
        ),
      );
      return;
    }
    this.items.set([...actual, { producto, cantidad: 1 }]);
  }

  quitar(id: number): void {
    this.items.set(this.items().filter((item) => item.producto.id !== id));
  }

  vaciar(): void {
    this.items.set([]);
  }
}
