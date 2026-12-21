package loja;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.math.BigDecimal;
import org.junit.jupiter.api.Test;

class FreteServiceTest {
    private final FreteService service = new FreteService();

    @Test
    void cobraFreteAbaixoDoMinimo() {
        assertEquals(new BigDecimal("65.00"), service.total(new BigDecimal("50.00")));
    }

    @Test
    void totalNoValorMinimo() {
        assertEquals(new BigDecimal("115.00"), service.total(new BigDecimal("100.00")));
    }
}
