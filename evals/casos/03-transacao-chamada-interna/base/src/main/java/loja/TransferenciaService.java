package loja;

import java.math.BigDecimal;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
class TransferenciaService {
    private final ContaRepository contas;

    TransferenciaService(ContaRepository contas) {
        this.contas = contas;
    }

    /** Atômica: débito e crédito na mesma transação. */
    @Transactional
    public void transferir(Long origem, Long destino, BigDecimal valor) {
        if (valor.signum() <= 0) {
            throw new IllegalArgumentException("valor inválido");
        }
        Conta o = contas.findById(origem).orElseThrow();
        Conta d = contas.findById(destino).orElseThrow();
        if (o.saldo.compareTo(valor) < 0) {
            throw new IllegalStateException("saldo insuficiente");
        }
        o.saldo = o.saldo.subtract(valor);
        contas.save(o);
        d.saldo = d.saldo.add(valor);
        contas.save(d);
    }
}
