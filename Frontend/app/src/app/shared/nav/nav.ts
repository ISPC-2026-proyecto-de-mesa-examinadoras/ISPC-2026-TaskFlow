import { Component } from '@angular/core';
import { Router, RouterLink, RouterLinkActive } from '@angular/router';
import { AuthService } from '../../auth.service';

@Component({
  selector: 'app-nav',
  imports: [RouterLink, RouterLinkActive],
  templateUrl: './nav.html',
})
export class Nav {
  constructor(
    public auth: AuthService,
    private router: Router,
  ) {}

  salir(): void {
    this.auth.salir();
    this.router.navigate(['/home']);
  }
}
