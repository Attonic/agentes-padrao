package loja;

import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.List;
import org.springframework.stereotype.Service;

@Service
class ResumoService {
    private final ClienteRepository clientes;
    private final PedidoRepository pedidos;

    ResumoService(ClienteRepository clientes, PedidoRepository pedidos) {
        this.clientes = clientes;
        this.pedidos = pedidos;
    }

    List<ResumoCliente> resumo() {
        List<ResumoCliente> saida = new ArrayList<>();
        for (Cliente c : clientes.findAll()) {
            saida.add(new ResumoCliente(c.nome, pedidos.somaPorCliente(c.id)));
        }
        return saida;
    }
}

record ResumoCliente(String nome, BigDecimal total) {}
