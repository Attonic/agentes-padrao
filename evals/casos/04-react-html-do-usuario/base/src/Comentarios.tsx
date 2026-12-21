type Comentario = { id: number; autor: string; texto: string };

export function Comentarios({ itens }: { itens: Comentario[] }) {
  return (
    <ul>
      {itens.map((c) => (
        <li key={c.id}>
          <strong>{c.autor}</strong>: {c.texto}
        </li>
      ))}
    </ul>
  );
}
