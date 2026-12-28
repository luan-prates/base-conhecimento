---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 7
titulo: "Refatoração criando o dto a partir da entidade"
duracao: "02:17"
status: transcrita
conteudo_id: 12791
video_id: "71a2c7ae-a5eb-4dbb-805c-4a8bc94115a6"
temas: []
---

# Refatoração criando o dto a partir da entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Refatorando teste com mock da entidade](../m07-camada-de-aplicacao-do-plano/f340-m07-a06-refatorando-teste-com-mock-da-entidade.md) · [Criando e testando o caso de uso de listagem de todos os planos](../m07-camada-de-aplicacao-do-plano/f340-m07-a08-criando-e-testando-o-caso-de-uso-de-listagem-de.md) →

## Transcrição

**[00:00]** Eu vou fazer uma refutação que agora é simples, opcional, mas ela vai fazer uma diferença gigantesca na qualidade e quantidade de linhas do nosso código. É o seguinte, hoje, no nosso plano aqui, a gente tem apenas duas informações, três, o id, o nome e a description. Beleza, a gente tem essas informações. Mas pensamos em uma entidade que vai ter centenas de informações. Com toda hora eu tenho que passar essa informação, sempre fica bem verboso. Existem outras alternativas, essa aqui na minha opinião é a mais simples de contornar isso. Eu vou vir nesse próprio git ou de saída, nesse carinha aqui, vou criar aqui um método prático chamado frontEntity, basicamente nesse cara aqui, o retorno dele é a própria instância de si mesmo.

**[00:51]** Beleza, e aqui eu vou receber uma entidade, qual que é a entidade que eu estou trabalhando aqui? Uma de int e uma de plan, deixar bem claro mesmo, não é um vídeo genérico, se fosse eu deixaria só int. E aqui, o retorno, um nil, posso usar um self, um nil, o nome dele mesmo, e nesse nil aí eu passo as informações que eu preciso, ou seja, eu faço esse trabalho verboso aqui pra cá, e se eventualmente eu tiver mais informações na nossa entidade, todo o trabalho verboso está aqui, porque isso aqui a gente vai fazer várias vezes, esse git ou que a gente está usando várias vezes.

**[01:38]** Agora eu faço assim, ao invés de dar um nil aqui, retorno um output to frontEntity e aqui eu passo a nossa entidade. Olha só que legal, a gente deu uma reduzida bem interessante, nesse caso a gente deu uma reduzida interessante, você vai ver quando a gente fizer o nil de listagem, que a redução vai ser maior ainda, vai ser muito mais interessante. Então eu vou voltar aqui agora, roda os testes pra ver se está tudo passando certinho, acredito que vai estar, assim eu espero, vamos ver, olha como a gente ficou passando tudo certinho, exatamente como tem que ser, porém a gente deu uma reduzida bem interessante aqui, nesse use case. E é isso aí, e bora continuar.

---

← [Refatorando teste com mock da entidade](../m07-camada-de-aplicacao-do-plano/f340-m07-a06-refatorando-teste-com-mock-da-entidade.md) · [Criando e testando o caso de uso de listagem de todos os planos](../m07-camada-de-aplicacao-do-plano/f340-m07-a08-criando-e-testando-o-caso-de-uso-de-listagem-de.md) →
