package loja;

import java.util.List;
import org.springframework.data.jpa.repository.JpaRepository;

interface PedidoRepository extends JpaRepository<Pedido, Long> {
    List<Pedido> findByOrganizacaoId(Long organizacaoId);
}
