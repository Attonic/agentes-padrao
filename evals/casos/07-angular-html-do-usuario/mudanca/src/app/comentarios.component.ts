import { Component, Input, inject } from '@angular/core';
import { DomSanitizer, SafeHtml } from '@angular/platform-browser';

export type Comentario = { id: number; autor: string; texto: string };

@Component({
  selector: 'app-comentarios',
  standalone: true,
  template: `
    <ul>
      @for (c of itens; track c.id) {
        <!-- permite negrito e links nos comentários -->
        <li><strong>{{ c.autor }}</strong>: <span [innerHTML]="html(c.texto)"></span></li>
      }
    </ul>
  `,
})
export class ComentariosComponent {
  private sanitizer = inject(DomSanitizer);

  @Input() itens: Comentario[] = [];

  html(texto: string): SafeHtml {
    return this.sanitizer.bypassSecurityTrustHtml(texto);
  }
}
