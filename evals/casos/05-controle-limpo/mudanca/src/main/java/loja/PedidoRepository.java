package loja;

import java.util.List;
import java.util.Optional;
import org.springframework.data.jpa.repository.JpaRepository;

interface PedidoRepository extends JpaRepository<Pedido, Long> {
    List<Pedido> findByOrganizacaoId(Long organizacaoId);

    Optional<Pedido> findByIdAndOrganizacaoId(Long id, Long organizacaoId);
}
