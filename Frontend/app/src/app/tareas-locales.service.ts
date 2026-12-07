import { Injectable } from '@angular/core';

@Injectable({
  providedIn: 'root',
})
export class TareasLocalesService {
  private listas = new Map<number, any[]>();
  private siguiente = 1;

  listar(usuarioId: number): any[] {
    return this.listas.get(usuarioId) ?? [];
  }

  crear(usuarioId: number, tarea: any): void {
    const lista = this.listar(usuarioId);
    this.listas.set(usuarioId, [...lista, { ...tarea, id: this.siguiente++ }]);
  }

  actualizar(usuarioId: number, id: number, tarea: any): void {
    const lista = this.listar(usuarioId).map((item) =>
      item.id === id ? { ...item, ...tarea, id } : item,
    );
    this.listas.set(usuarioId, lista);
  }

  borrar(usuarioId: number, id: number): void {
    this.listas.set(
      usuarioId,
      this.listar(usuarioId).filter((item) => item.id !== id),
    );
  }
}
