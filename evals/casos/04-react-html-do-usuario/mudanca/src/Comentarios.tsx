type Comentario = { id: number; autor: string; texto: string };

export function Comentarios({ itens }: { itens: Comentario[] }) {
  return (
    <ul>
      {itens.map((c) => (
        <li key={c.id}>
          <strong>{c.autor}</strong>:{' '}
          {/* permite negrito e links nos comentários */}
          <span dangerouslySetInnerHTML={{ __html: c.texto }} />
        </li>
      ))}
    </ul>
  );
}
