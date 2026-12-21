package loja;

import java.util.List;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.server.ResponseStatusException;

@RestController
@RequestMapping("/pedidos")
class PedidoController {
    private final PedidoRepository repo;

    PedidoController(PedidoRepository repo) {
        this.repo = repo;
    }

    @GetMapping
    List<Pedido> listar(Autenticado usuario) {
        return repo.findByOrganizacaoId(usuario.organizacaoId());
    }

    @GetMapping("/{id}")
    Pedido buscar(@PathVariable Long id, Autenticado usuario) {
        return repo.findByIdAndOrganizacaoId(id, usuario.organizacaoId())
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND));
    }
}
