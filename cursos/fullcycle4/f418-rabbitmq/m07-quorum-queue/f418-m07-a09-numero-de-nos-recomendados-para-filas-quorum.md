---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Quorum Queue"
aula: 9
titulo: "Número de nós recomendados para filas quorum"
duracao: "04:18"
status: transcrita
conteudo_id: 16083
video_id: "53ac8b9d-064a-4023-9750-dd6918d3494a"
temas: []
---

# Número de nós recomendados para filas quorum

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Quorum Queue](f418-m07-quorum-queue.md)

← [Testando disponibilidade das filas quorum](../m07-quorum-queue/f418-m07-a08-testando-disponibilidade-das-filas-quorum.md) · [Limitações das filas quorum](../m07-quorum-queue/f418-m07-a10-limitacoes-das-filas-quorum.md) →

## Transcrição

**[00:00]** Nesta aula eu quero falar especificamente do algoritmo de Raft, esse algoritmo que permite essa alta disponibilidade das filas quorum implementado pelo RaftMQ. Nós falamos lá na aula de anatomia da fórmula, essa fórmula aqui do n dividido por 2 mais 1, em que aqui se dera um número decimal, arredonda para baixo. Então tem a tabelinha ali do número de nós e qual é o quórum, qual é a maioria. Para formar um quórum é necessário ter pelo menos três nós, como nós já falamos, mas aí eu posso escolher quatro nós, cinco nós, seis, sete, por aí vai. Olhando para essa tabela aqui nós podemos ver algumas, discutir algumas questões interessantes.

**[00:47]** Quando eu tenho três nós, o quórum é dois. Quando eu tenho quatro nós, o quórum é três. Então, com três nós, eu posso ter um nó falhando. Com quatro, apesar de aumentar um nó para ter o quórum, eu só posso ter um nó falhando também. Então, nós não ganhamos tanta eficiência assim. Estamos consumindo mais recursos. Se eu vou para 5 nós, o quórum é 3, então posso ter 2 nós com falha. Então aqui eu sou mais eficiente tanto no consumo dos recursos quanto também na tolerância a falhas.

**[01:34]** Então uma dica muito importante sobre isso é que... vamos falar assim, uma recomendação, Você não está fazendo nada de errado Mas recomendado Usar Nós ímpares Ou Recomendado ter Um número Ímpar de nós. O tempo vai ser melhor. Vamos pegar aqui o caso do 4. Então, imaginando que aqui eu tenho 4 nós, um deles vai ser o líder. E nós aprendemos que tem que ser o quórum entrar em consenso para garantir o estado do sistema.

**[02:30]** A ideia é justamente essa, eu tenho esse estado que está replicado entre vários agentes, distribuídos em vários locais diferentes, então tem que ser o quórum para poder garantir que aquele estado seja o correto, que ser o quórum para poder garantir que aquele estado seja o correto, ou que aquela operação foi feita pelo quórum. Quando eu tenho 4, eu posso ter esse carinha aqui como líder, ele concorda com esse outro, mas esses outros dois aqui não concordam. Então para poder formar a maioria, eu tenho que ter 3, pelo menos. Então, quando eu tenho um número par, pode ter problemas para poder entrar no consenso desse estado do sistema.

**[03:21]** Agora, quando eu tenho um número ímpar, isso se torna mais fácil. Também na documentação do ReptMQ, para a questão das filas quorum, é recomendado que você tenha no máximo sete nós para aquela fila. Não significa que o total do seu cluster de ReptMq vai ter sete nós, pode ter cinquenta, mas se você está criando uma fila, use no máximo sete nós como fator de replicação. Ou seja, nós temos o XCORREL INITIAL GROUP SIZE, você pode definir quando você está criando a fila, isso pode ser definido lá pelo RAPTIME KILL MANAGEMENT. Então, contando com o líder no máximo 7 para que você não perca desempenho. Essa é a recomendação formal ali da documentação, mas é importante entender essa questão também dos números ímpares para que a gente aproveite o melhor do serviço.

---

← [Testando disponibilidade das filas quorum](../m07-quorum-queue/f418-m07-a08-testando-disponibilidade-das-filas-quorum.md) · [Limitações das filas quorum](../m07-quorum-queue/f418-m07-a10-limitacoes-das-filas-quorum.md) →
