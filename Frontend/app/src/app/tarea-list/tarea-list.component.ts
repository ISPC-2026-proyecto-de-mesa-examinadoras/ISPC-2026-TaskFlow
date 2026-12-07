import { ChangeDetectorRef, Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { TareaService } from '../tarea.service';
import { AuthService } from '../auth.service';
import { RouterLink } from '@angular/router';

@Component({
  selector: 'app-tarea-list',
  imports: [CommonModule, FormsModule, RouterLink],
  templateUrl: './tarea-list.component.html',
  styleUrl: './tarea-list.component.css',
})
export class TareaListComponent implements OnInit {
  tareas: any[] = [];
  titulo = '';
  descripcion = '';
  completada = false;
  error = '';
  editandoId: number | null = null;
  editTitulo = '';
  editDescripcion = '';
  editCompletada = false;

  constructor(
    private tareaService: TareaService,
    public auth: AuthService,
    private cd: ChangeDetectorRef,
  ) {}

  ngOnInit(): void {
    if (this.auth.usuario()) {
      this.cargarTareas();
    }
  }

  cargarTareas(): void {
    this.tareaService.getTareas().subscribe({
      next: (data) => {
        this.tareas = data;
        this.error = '';
        this.cd.detectChanges();
      },
      error: () => {
        this.error = 'No se pudo cargar el listado. Revisá que el backend esté en el puerto 8000.';
        this.cd.detectChanges();
      },
    });
  }

  crear(): void {
    this.tareaService
      .crearTarea({
        titulo: this.titulo,
        descripcion: this.descripcion,
        completada: this.completada,
      })
      .subscribe({
        next: () => {
          this.titulo = '';
          this.descripcion = '';
          this.completada = false;
          this.cargarTareas();
        },
        error: () => {
          this.error = 'No se pudo crear la tarea.';
          this.cd.detectChanges();
        },
      });
  }

  editar(tarea: any): void {
    this.editandoId = tarea.id;
    this.editTitulo = tarea.titulo;
    this.editDescripcion = tarea.descripcion;
    this.editCompletada = tarea.completada;
    this.cd.detectChanges();
  }

  cancelar(): void {
    this.editandoId = null;
    this.cd.detectChanges();
  }

  guardar(): void {
    if (this.editandoId === null) {
      return;
    }
    this.tareaService
      .actualizarTarea(this.editandoId, {
        titulo: this.editTitulo,
        descripcion: this.editDescripcion,
        completada: this.editCompletada,
      })
      .subscribe({
        next: () => {
          this.editandoId = null;
          this.cargarTareas();
        },
        error: () => {
          this.error = 'No se pudo modificar la tarea.';
          this.cd.detectChanges();
        },
      });
  }

  borrar(tarea: any): void {
    this.tareaService.borrarTarea(tarea.id).subscribe({
      next: () => this.cargarTareas(),
      error: () => {
        this.error = 'No se pudo borrar la tarea.';
        this.cd.detectChanges();
      },
    });
  }
}
