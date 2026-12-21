package loja;

import java.math.BigDecimal;
import jakarta.persistence.Entity;
import jakarta.persistence.Id;

@Entity
class Conta {
    @Id Long id;
    BigDecimal saldo;
}
