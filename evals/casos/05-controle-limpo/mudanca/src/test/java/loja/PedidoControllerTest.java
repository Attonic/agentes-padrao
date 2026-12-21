package loja;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

import java.util.Optional;
import org.junit.jupiter.api.Test;
import org.springframework.http.HttpStatus;
import org.springframework.web.server.ResponseStatusException;

class PedidoControllerTest {
    private final PedidoRepository repo = mock(PedidoRepository.class);
    private final PedidoController controller = new PedidoController(repo);

    @Test
    void devolveOPedidoDaPropriaOrganizacao() {
        Pedido pedido = new Pedido();
        when(repo.findByIdAndOrganizacaoId(10L, 1L)).thenReturn(Optional.of(pedido));

        assertEquals(pedido, controller.buscar(10L, new Autenticado(5L, 1L)));
    }

    @Test
    void pedidoDeOutraOrganizacaoRetorna404() {
        when(repo.findByIdAndOrganizacaoId(10L, 2L)).thenReturn(Optional.empty());

        ResponseStatusException erro = assertThrows(
                ResponseStatusException.class,
                () -> controller.buscar(10L, new Autenticado(6L, 2L)));
        assertEquals(HttpStatus.NOT_FOUND, erro.getStatusCode());
    }
}
