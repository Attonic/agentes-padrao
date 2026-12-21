package loja;

import java.math.BigDecimal;
import org.springframework.stereotype.Service;

@Service
public class FreteService {
    private static final BigDecimal MINIMO_FRETE_GRATIS = new BigDecimal("100.00");
    private static final BigDecimal FRETE_PADRAO = new BigDecimal("15.00");

    public BigDecimal total(BigDecimal subtotal) {
        if (subtotal.compareTo(MINIMO_FRETE_GRATIS) >= 0) {
            return subtotal;
        }
        return subtotal.add(FRETE_PADRAO);
    }
}
