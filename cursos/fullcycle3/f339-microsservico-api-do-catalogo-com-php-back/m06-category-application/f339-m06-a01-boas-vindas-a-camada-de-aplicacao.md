---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Category Application"
aula: 1
titulo: "Boas-vindas a camada de aplicação"
duracao: "03:00"
status: transcrita
conteudo_id: 10876
video_id: "a9b8654e-ff39-4f3a-8398-2b9f61c72dac"
temas: []
---

# Boas-vindas a camada de aplicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Category Application](f339-m06-category-application.md)

← [Usar trait nas entidades](../m05-domain-category/f339-m05-a15-usar-trait-nas-entidades.md) · [Diferença entre arquitetura de software para design de software](../m06-category-application/f339-m06-a02-diferenca-entre-arquitetura-de-software-para.md) →

## Transcrição

**[00:00]** Agora que a gente já fez a nossa camada de domínio, ou seja, ali as nossas entidades, agora a gente desce para o próximo nível, ou seja, a gente trabalhou aqui, agora a gente vai trabalhar nos nossos use cases, casos de uso, que agora é de um ponto bem importante, é justamente o que eu fiz aqui agora, por exemplo, a gente tem que seguir exatamente essa dinâmica. O que eu fiz aqui agora, ele afeta muito essa camada, mas eu não posso pegar coisas da camada de baixo, ou seja, na camada de infra, nessa camada onde a gente tem os gateways, os presenters, os controllers, não posso pegar o conteúdo daqui e deixar ele modificar o nosso use case. Então, basicamente, o nosso use case agora, ele serve como, por exemplo, um gateway, onde ele pega os dados, ele recebe dados, a gente trabalha com os patterns para receber esses dados, e direciona, então ele interage com a camada de domínio, que é a nossa entidade normal, e para trabalhar com a camada de baixo e a camada de infra, a gente trabalha agora com o conceito de inversão de dependência, a gente trabalha com interfaces, aí a gente aplica agora também princípios do SOLID para trabalhar de forma bem concisa, porque um ponto importante, tem que ter um contrato muito bem definido para eu saber o que eu vou receber da minha camada de baixo, para eu não quebrar esses princípios, ou seja, o que eu fizer nessa camada daqui, não quebra o que tem no nosso use case que a gente vai trabalhar agora.

**[01:24]** Talvez fique um pouco difícil entender essa dinâmica só na teoria, mas agora na prática vai fazer muito sentido, e é exatamente isso que a gente vai fazer a partir de agora. Novamente, a gente vai trabalhar com o TDD seguido bem a risca, fazendo nossos testes unitários, depois fazendo nossos testes de integração, e quando fizer um teste de integração a gente vai enfiar o Laravel aqui, um framework, pode ser o Laravel, pode ser o Hyper-F, poderia ser o Symfony, Laminas, não importa, o importante é simplesmente entender o conceito e aplicar ele independente do framework, porque um ponto importante quando a gente trabalha com arquitetura limpa, que é um dos princípios que a gente está aplicando aqui, é terceirizar essas decisões, ou seja, qual framework eu vou utilizar, depois eu tomo essa decisão, qual driver de banco de dados eu vou utilizar, depois eu tomo a decisão, como que eu vou responder a essa aplicação, como essa aplicação que eu vou trabalhar com, por exemplo, o GraphQL, a gente vai trabalhar isso, vai ser uma aplicação CLI, pra mim não importa, então eu estou trabalhando bem meus use cases, essa camada de application aqui, trabalhando bem essa parte agora, a gente já tem um domínio bem modelado, bem isolado, bem definido, bem testado, então agora esses conceitos, que são decisões que eu posso tomar depois, fica muito mais relevante, então a gente aplicando centralização analógica dessa forma, seguindo essa arquitetura aqui, respeitando essa sequência, então todas essas decisões eu posso tomar depois, e eu posso aproveitar isso pra responder, seja pra uma CLI, pra um GraphQL, pra um API REST, tanto faz, então é exatamente o que a gente vai fazer a partir de agora, a gente vai trabalhar nessa camada de aqui, é isso aí, e bora pra prática.

---

← [Usar trait nas entidades](../m05-domain-category/f339-m05-a15-usar-trait-nas-entidades.md) · [Diferença entre arquitetura de software para design de software](../m06-category-application/f339-m06-a02-diferenca-entre-arquitetura-de-software-para.md) →
