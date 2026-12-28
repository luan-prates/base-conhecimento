---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 6
titulo: "Revisando os demais use cases"
duracao: "01:19"
status: transcrita
conteudo_id: 17850
video_id: "fa268c9d-6b6e-4293-b08e-2e5399aa2965"
temas: []
---

# Revisando os demais use cases

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Criando a query List Reservations](../m05-cqs-e-cqrs/f420-m05-a05-criando-a-query-list-reservations.md) · [Segregação de banco de dados](../m05-cqs-e-cqrs/f420-m05-a07-segregacao-de-banco-de-dados.md) →

## Transcrição

**[00:00]** Pessoal, já refatorei os demais use cases e agora eu vou apresentar para vocês bem superficialmente aquilo que eu fiz. Eu movi aqui o getReservation para dentro da pasta queries, já que é uma query, e o que nós alteramos, além dos nomes, claro, foi o nosso render para agora chamar aqui o nosso DAO. Então eu criei também um novo método dentro do nosso reservation DAO. Observe que nós temos aqui uma query bem similar com aquela que nós vimos na aula anterior, porém a busca é pelo ID. Temos o mapeamento aqui do DTO para o Reservation Result e basicamente é isso. Além disso, quando nós temos aqui um retorno NULL, nós retornamos a Not Found Exception para manter a mesma lógica que nós tínhamos antes. Além disso, eu precisei mover também aqui os outros Use Cases para a pasta Comandos.

**[00:46]** Então nós temos aqui esses comandos e não precisaram ser alterados porque o modelo que nós já utilizávamos era o modelo de escrita. passando pelo repositório e pelo domínio. Além disso, eu ajustei aqui o reservation repository, removendo aquele método de busca de listagem pelo guest ID. Então, a maioria dos nossos repositórios, quando utilizamos CQRS, vai conter aqueles métodos genéricos de busca pelo ID, de criação, de atualização e, se necessário, de exclusão.

---

← [Criando a query List Reservations](../m05-cqs-e-cqrs/f420-m05-a05-criando-a-query-list-reservations.md) · [Segregação de banco de dados](../m05-cqs-e-cqrs/f420-m05-a07-segregacao-de-banco-de-dados.md) →
