---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Hexagonal e Clean Architecture"
modulo: "Problemas Arquiteturais no Projeto"
aula: 5
titulo: "Duplicação de código"
duracao: "07:40"
status: transcrita
conteudo_id: 17335
video_id: "1efd1497-3c0f-40c0-a64b-ae36020346bd"
temas: []
---

# Duplicação de código

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Hexagonal e Clean Architecture](../f417-arquitetura-hexagonal-e-clean-architecture.md) › [Problemas Arquiteturais no Projeto](f417-m02-problemas-arquiteturais-no-projeto.md)

← [Fat controllers e violação de camadas](../m02-problemas-arquiteturais-no-projeto/f417-m02-a04-fat-controllers-e-violacao-de-camadas.md) · [Introdução aos fundamentos da Clean Architecture](../m03-fundamentos-da-clean-architecture/f417-m03-a01-introducao-aos-fundamentos-da-clean-architecture.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre duplicação de código, que é um problema para, inclusive, esse projeto que nós estamos. Mas é um ponto interessante porque temos pessoas com visões distintas e embates na comunidade de tecnologia, como eu sou a favor da duplicação em determinados contextos, outras são totalmente contra, eu gosto de abstrair tudo, enfim. Mas eu quero falar sobre o que o Uncle Bob diz no Clean Architecture. Ele diz que nós temos dois tipos de duplicações, uma que é acidental, que dois trechos de regras de negócios distintos acabam tendo códigos semelhantes ou, às vezes, idênticos, mas como são regras de negócios distintas, tem necessidades distintas e elas vão seguindo caminhos distintos ao longo do tempo, ficando diferentes. Mas temos aquela duplicação intencional, que é aquele Ctrl-C, Ctrl-V, que a gente vai fazendo pelo código. Nós podemos ver isso aqui no nosso projeto com a regra de validação de e-mail. Temos aqui um primeiro trecho para verificar se o e-mail não é vazio, depois para ver se tem um arroba e depois uma regex.

**[01:15]** Validar e-mails seria muito comum na criação do usuário, na criação do customer, em vários outros lugares. Então, dessa forma que está aqui, nós acabaremos copiando esse trecho para vários lugares. E se nós descobríssemos um bug? Como eu teria que mudar em todos esses lugares? Então, esse tipo aqui de duplicação é aquela duplicação intencional. Nós poderíamos ter uma abstração para poder centralizar esse comportamento. Então, vamos ver aqui visões das consequências técnicas e arquiteturais. Primeiro, de consequências técnicas. Código duplicado vai dificultar a manutenção justamente por conta disso. Você vai ter que ter a rastreabilidade de todos os lugares, modificar exatamente em todos os lugares e tomara que você tenha testes para fazer toda essa validação.

**[02:10]** É porque mudanças em uma parte não refletem em outra. E aqui nós poderíamos ter pelo menos um email validation. Passando o email. IsValid. Tem várias formas de fazer. Fazendo dessa forma, pelo menos, nós temos uma centralização dessa regra de validação nessa estrutura, uma abstração. Eu teria esse trecho reusado em vários lugares. Isso aqui seria uma duplicação de código também. Mas a questão é que essa duplicação é uma duplicação boa. Porque estou reusando a estrutura. Às vezes, se eu estiver reusando estruturas... Eu tenho uma estrutura aqui XPTO 1 e xpto2 aqui. Aí no outro serviço eu tenho esse trecho e mais um xpto3. É bom que o Bob fala que isso aqui não é errado. Porque eu tenho as minhas abstrações, eu estou reutilizando essas abstrações em algum momento, ou essa aqui vai ter um comportamento diferente, ou essa aqui. Agora, diferente se eu tivesse todo o código mais primordial declarado e duplicasse esse código pra cá. Entende a diferença?

**[03:53]** Eu posso ter duplicação desde que eu abstraia comportamentos. Mas aí vem também uma coisa que eu falo muito para os alunos. Cuidado com determinadas abstrações, porque aí você começa a achar que duplicação de código que a gente viu aqui não é ruim, necessariamente. Você começa a querer abstrair tudo, igual aquele comportamento que está aqui. Ah, eu tenho esse comportamento nos dois lugares, aí eu vou criar uma outra abstração Para abstrair tudo isso. A gente vai ver isso nos casos de uso, porque você vai ter necessidades distintas. Então você começa a fazer com que a sua abstração tenha que atender essas várias necessidades, violando o Single Responsibility Principle. E a sua abstração toda hora vai correr o risco de ter bugs, porque aumentou o risco de mudança.

**[04:49]** Quanto mais imutável seja uma classe, mais ela tende a ser estável A duplicação não é ruim, você precisa analisar o contexto. De consequências arquiteturais, temos a violação da inversão de dependência, principalmente se nós tivéssemos aqui... Estamos utilizando até o código sem bibliotecas para poder fazer essa validação, mas provavelmente ficaríamos utilizando o Zod, essas coisas aqui do JavaScript, Yelp, Class Validator. Utilizando diretamente aqui, vou duplicando em vários lugares, fazendo com que nós tenhamos a mesma consequência que do banco de dados.

**[05:43]** A validação é algo que muda bastante. Eu quero, às vezes, utilizar outra biblioteca. Pronto, aí eu vou ter que ficar agora mudando um monte. O Customer Service é afetado porque eu mudei a biblioteca de validação. Você vê que isso não faz sentido? Você vai ter que ficar rastreando em todos os lugares. Então, ter uma interface ou abstração ajuda a evitar essa dependência isola, limita as mudanças no código, melhorando o projeto. Falta de abstrações para dependências externas, justamente o que a gente está falando agora. Podemos ver isso exatamente aqui no OrderService também. Isso é muito comum. Estamos fazendo aqui A parte de pagamento, cadê a parte do Stripe? É isso que poderia ser uma estrutura. Inclusive, não deveríamos nem estar conhecendo o Stripe aqui no Other Controller.

**[06:50]** Aí em outro lugar também que eu tivesse o pagamento, ter um e-commerce não seria apenas no pedido, poderia ter outras cobranças, aí eu vou duplicar esse código aqui também. Aí tem que fazer uma mudança, tem que fazer em vários lugares, eu perco totalmente o controle. E a dificuldade de reutilização de código que obviamente está na cara. Eu tenho utilização nenhuma quando eu tenho esse tipo de duplicação. Diferente quando eu tenho abstração, eu tenho duplicação, mas eu tenho reutilização de código. Então, isso aqui fecha um pouco dos problemas que nós temos ali e agora já ficamos com um pouco mais alertas e com uma visão muito mais específica e apurada de problemas que acontecem nos nossos projetos.

---

← [Fat controllers e violação de camadas](../m02-problemas-arquiteturais-no-projeto/f417-m02-a04-fat-controllers-e-violacao-de-camadas.md) · [Introdução aos fundamentos da Clean Architecture](../m03-fundamentos-da-clean-architecture/f417-m03-a01-introducao-aos-fundamentos-da-clean-architecture.md) →
