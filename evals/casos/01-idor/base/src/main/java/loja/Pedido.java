package loja;

import jakarta.persistence.Entity;
import jakarta.persistence.Id;

@Entity
class Pedido {
    @Id Long id;
    Long organizacaoId;
    String descricao;
}
