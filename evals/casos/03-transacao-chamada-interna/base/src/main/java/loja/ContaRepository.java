package loja;

import org.springframework.data.jpa.repository.JpaRepository;

interface ContaRepository extends JpaRepository<Conta, Long> {}
