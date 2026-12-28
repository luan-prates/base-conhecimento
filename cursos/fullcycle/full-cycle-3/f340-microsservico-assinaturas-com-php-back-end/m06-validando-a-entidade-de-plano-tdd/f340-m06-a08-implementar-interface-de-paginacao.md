---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validando a Entidade de Plano + TDD"
aula: 8
titulo: "Implementar interface de paginação"
duracao: "02:32"
status: transcrita
conteudo_id: 12783
video_id: "20bcdbc1-03ff-415c-adc8-595c100063e4"
temas: []
---

# Implementar interface de paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validando a Entidade de Plano + TDD](f340-m06-validando-a-entidade-de-plano-tdd.md)

← [Criando interface de repositório da entidade do plano](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a07-criando-interface-de-repositorio-da-entidade-do.md) · [Corrigindo o namespace da entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a09-corrigindo-o-namespace-da-entidade.md) →

## Transcrição

**[00:00]** Então vamos agora implementar a nossa interface da paginação. Primeira coisa que eu preciso ter aqui, eu vou ter um método que vai retornar todos os itens. Então, por exemplo, a gente tem uma lista com 15 itens, então eu tenho que retornar esses 15 itens. Public Function, uma de Itens, e aqui vai retornar um Array. Esse Array não pode ser um Array do tipo, por exemplo, do Eloquent. Se eu estiver utilizando o Eloquent, Doctrine, enfim, não importa. Ele tem que retornar um tipo específico. Então eu vou documentar aqui que o tipo precisa ser um Array de std class. Beleza? Vou passar assim também.

**[00:51]** Vai retornar um Array de std class. O formato que eu espero. É um formato nulo. O que mais que eu preciso ter? Preciso ter aqui um que retorna o total. O total de itens que eu tenho. Esse é um inteiro. O que mais que a gente precisa para conseguir fazer a paginação? A last page. Qualquer última página. Também é um inteiro. O que mais a gente precisa para a paginação? A first page. A first page eu preciso? Talvez. O total per page. Ou seja, o total de itens por página. Também é um inteiro.

**[01:38]** Qual que é a próxima página? Aqui de next page. Um nome bem coerente. Retorna também um inteiro. E uma que retorna o previous page. Previous page. Beleza. Também retorna um inteiro. Acho que isso aqui está ok. A gente tem a próxima página, a página anterior. O total por página. O total geral. Acho que isso aqui já é o suficiente para a gente fazer a nossa paginação. Então a gente já tem a nossa interface muito bem definida. E com essa interface a gente consegue com maestria justamente fazer a interação do repositório ou seja, da nossa entidade como ela realmente precisa ser.

**[02:30]** É isso aí e bora continuar.

---

← [Criando interface de repositório da entidade do plano](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a07-criando-interface-de-repositorio-da-entidade-do.md) · [Corrigindo o namespace da entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a09-corrigindo-o-namespace-da-entidade.md) →
