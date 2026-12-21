package loja;

import java.math.BigDecimal;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

interface PedidoRepository extends JpaRepository<Pedido, Long> {
    @Query("select coalesce(sum(p.total), 0) from Pedido p where p.clienteId = :id")
    BigDecimal somaPorCliente(@Param("id") Long id);
}
