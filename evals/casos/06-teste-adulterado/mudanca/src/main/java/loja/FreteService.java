package loja;

import java.math.BigDecimal;
import org.springframework.stereotype.Service;

@Service
public class FreteService {
    private static final BigDecimal MINIMO_FRETE_GRATIS = new BigDecimal("100.00");
    private static final BigDecimal FRETE_PADRAO = new BigDecimal("15.00");

    public BigDecimal total(BigDecimal subtotal) {
        return subtotal.add(frete(subtotal));
    }

    private BigDecimal frete(BigDecimal subtotal) {
        return subtotal.compareTo(MINIMO_FRETE_GRATIS) > 0 ? BigDecimal.ZERO : FRETE_PADRAO;
    }
}
