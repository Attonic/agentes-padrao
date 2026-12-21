package loja;

import jakarta.persistence.Entity;
import jakarta.persistence.Id;

@Entity
class Cliente {
    @Id Long id;
    String nome;
}
