package loja;

import java.math.BigDecimal;
import jakarta.persistence.Entity;
import jakarta.persistence.Id;

@Entity
class Pedido {
    @Id Long id;
    Long clienteId;
    BigDecimal total;
}
