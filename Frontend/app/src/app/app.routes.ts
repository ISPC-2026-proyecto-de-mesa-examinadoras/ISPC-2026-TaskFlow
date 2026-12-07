import { Routes } from '@angular/router';
import { Home } from './pages/home/home';
import { QuienesSomos } from './pages/institucional/quienes-somos/quienes-somos';
import { TareaListComponent } from './tarea-list/tarea-list.component';
import { PaginaNotFound } from './pages/error/pagina-not-found/pagina-not-found';
import { Login } from './pages/auth/login/login';
import { Registro } from './pages/auth/registro/registro';
import { Usuarios } from './pages/usuarios/usuarios';
import { Panel } from './pages/panel/panel';

export const routes: Routes = [
  { path: '', redirectTo: 'home', pathMatch: 'full' },
  { path: 'home', component: Home },
  { path: 'quienes-somos', component: QuienesSomos },
  { path: 'tareas', component: TareaListComponent },
  { path: 'usuarios', component: Usuarios },
  { path: 'panel', component: Panel },
  { path: 'login', component: Login },
  { path: 'registro', component: Registro },
  { path: '**', component: PaginaNotFound },
];
