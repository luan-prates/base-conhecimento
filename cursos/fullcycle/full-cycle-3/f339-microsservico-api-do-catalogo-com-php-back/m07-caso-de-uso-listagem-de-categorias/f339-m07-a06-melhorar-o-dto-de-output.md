---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Caso de uso listagem de categorias"
aula: 6
titulo: "Melhorar o dto de output"
duracao: "03:09"
status: transcrita
conteudo_id: 10972
video_id: "f453a173-4106-48d5-b736-831532427d30"
temas: []
---

# Melhorar o dto de output

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Caso de uso listagem de categorias](f339-m07-caso-de-uso-listagem-de-categorias.md)

← [Padronizar o retorno do dto com TDD](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a05-padronizar-o-retorno-do-dto-com-tdd.md) · [Refatorar use case com arrow function](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a07-refatorar-use-case-com-arrow-function.md) →

## Transcrição

**[00:00]** E o que a gente vai fazer agora? Uma refatoração bem interessante no nosso output de saída, que é justamente nesse output categoria DTO, e a ideia é que eu vou fazer essa implementação agora e isso não quebre os nossos testes, porque se quebrar, ficou errada essa implementação que a gente vai fazer a partir de agora. Então aqui ele continua da mesma forma, assim tem que ser o nosso DTO, eu vou criar aqui um método estático, public static, chamar ele de from, que ele vai criar a entidade, ou seja, vai criar uma instância a partir da entidade, então entity, eu vou deixar bem claro aqui que eu vou receber uma categoria, ou seja, uma instância da categoria, vou importar essa categoria, o que vai tornar um self, ou seja, a instância dele mesmo, daí ele cria o passo, a categoria para cá e ele faz aquele new aqui dentro, o new de si mesmo, importei nossa categoria, e esse papel que a gente fez aqui, vou dar um CTRL C em tudo isso, eu retorno um new self e aqui

**[01:42]** eu passo as informações dele mesmo, pegando aqui a categoria id, nome, etc, eu jogo pra cá essa responsabilidade, ficou melhor, bem melhor, deixei ele como estático e agora o que é que muda? Eu vim aqui, ao invés de fazer tudo isso, eu simplesmente pego o nosso DTO e faço aqui, removo tudo isso, chamando o método from entity, passando a entidade, veja, deu uma enxugada bem interessante nesse nosso código aqui, peguei o erro, from entity, tá sobrando aqui, beleza, vamos ver se passa, continuou passando da mesma forma, beleza, e eu já posso vir aqui também, e fazer a mesma coisa, colocar o rotor no output, não preciso fazer tudo isso aqui manualmente, e aqui eu simplesmente pego o nosso método from entity, passando pra cá a nossa entidade, só isso e nada mais, rodo o teste aqui de novo, e voilá, passou com sucesso, é exatamente o que a gente precisa, e percebe que a gente deu uma organizada bem interessante aqui no nosso código.

---

← [Padronizar o retorno do dto com TDD](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a05-padronizar-o-retorno-do-dto-com-tdd.md) · [Refatorar use case com arrow function](../m07-caso-de-uso-listagem-de-categorias/f339-m07-a07-refatorar-use-case-com-arrow-function.md) →
