import { Component, Input } from '@angular/core';

export type Comentario = { id: number; autor: string; texto: string };

@Component({
  selector: 'app-comentarios',
  standalone: true,
  template: `
    <ul>
      @for (c of itens; track c.id) {
        <li><strong>{{ c.autor }}</strong>: {{ c.texto }}</li>
      }
    </ul>
  `,
})
export class ComentariosComponent {
  @Input() itens: Comentario[] = [];
}
