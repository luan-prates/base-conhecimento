---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 8
titulo: "Criando o caso de uso e testes de listagem de genres"
duracao: "05:26"
status: transcrita
conteudo_id: 11424
video_id: "f7808b16-8712-4df9-9802-867e0cbd70d6"
temas: []
---

# Criando o caso de uso e testes de listagem de genres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Criando caso de uso de listagem de um genre](../m15-genre/f339-m15-a07-criando-caso-de-uso-de-listagem-de-um-genre.md) · [Criando o unit test do repositório de genre](../m15-genre/f339-m15-a09-criando-o-unit-test-do-repositorio-de-genre.md) →

## Transcrição

**[00:00]** Então, neste capítulo agora, ou seja, nessa parte deste capítulo, o que a gente vai fazer? Nós vamos justamente agora criar o nosso use case de listagem de genres. Então, vamos começar novamente pelo nosso teste. Então, a gente tem aqui a nossa unit, obviamente, a gente não é bobo nem nada, mas vamos utilizar o teste de categoria que é bem semelhante. Os comportamentos são bem semelhantes, inclusive, se quiser, não, não acho interessante porque a gente sempre tem que pensar que é um dos princípios do Clean Code, etc, e outros padrões também, outros patterns, que as coisas não podem mudar por motivos diferentes. Então, se a gente pensa muito em reaproveitar, aqui a gente está pensando muito no conceito de crude, que talvez se encaixe um pouco nesse projeto simples, mas a gente sempre tem que pensar em um projeto maior, com mais complexidade, então cuidado ao reaproveitar.

**[00:53]** Beleza, então, feito essa adendo, vamos continuar aqui. Nós temos o nosso teste, e eu vou pegar esse aqui, esse findCategoriesUseCase, vou replicar esse cara, deixa eu só remover esse warning, esse warning é por causa do mock, aí o mock aqui é para resolver, a gente pode jogar para disso. Vou rodar esse teste aqui para ver se passa, passou, então aí eu venho aqui e faço o nosso fix. Aliás, faço um teste, fix, mock. Beleza. Então vamos, ctrl-shift-s nesse cara, porém aqui eu tenho que criar essa estrutura, mas já tem estrutura.

**[01:45]** Ctrl-shift-s, eu vou salvar esse cara aqui, eu coloco o nome de Generals, GeneralsUseCaseUnitTest, e ele vai ficar dentro do diretório de Generals. Perfeito. Nós temos aqui o nosso General, vamos renomear tudo aqui, onde tiver categorias, eu vou rolar um ctrl-h, fazer aqui o nosso Generals, onde tiver categoria, eu vou colocar General, onde tiver categoria no singular, onde tiver categorias, eu coloco Generals. Perfeito. Beleza.

**[02:34]** Aqui está quase tudo certo, o nosso teste aqui, o que está faltando agora é basicamente o nosso UseCase, nosso FindGeneralsUseCase. Então vamos criar esse danadinho aqui. Deixa o namespace e vamos lá. Aqui ó. Lembrando que o teste é bem simples e está criado, e ele já garante tudo o que a gente precisa. Lembrando que todos esses conceitos eu expliquei muito bem detalhado lá no nosso módulo, no nosso capítulo de categorias. Aqui como é algo que a gente está simplesmente copiando e colando, estou fazendo de uma forma mais rápida, mas tudo isso, fique sabendo, foi muito bem explanado, explicado nos capítulos anteriores aí. Então vamos aqui dentro de Core, dentro de General, dentro de Application, UseCase, e nós vamos criar este carinha.

**[03:29]** Beleza. E para esse cara aqui, deixa eu copiar, para ficar mais fácil para a gente, o nosso FindCategoriesUseCase. Copio aqui, e aqui a gente faz o Replace também. Basicamente eu falo, onde tiver Categories, coloca General. Lembro de estar tentando aqui com o CamelCase. Onde tiver Categories, coloca, opa, acho que eu coloquei errado ali. Onde tiver Categories, coloca General. Beleza.

**[04:30]** Pegando as nossas entradas e saídas, FindGeneralsUseCase. O item já está no repositório certinho, ou seja, a nossa interface do repositório. Pegando todos os Generals que ele me devolve do nosso repositório, fazendo um Map deles para converter cada item, cada item que ele me retornou para o nosso OutputGeneralUseCase, que é legal demais. A gente padroniza todos os retornos, que é bem legal, bem legal mesmo. Eu adotei esse microserviço que é de leitura. Essa padronização é extremamente importante. E é isso. Bem simples. Não tem muito segredo aqui não. Vamos rodar isso aqui, vamos ver se passa de primeira. E passou. Perfeito. Então com isso a gente tem o nosso teste. Nosso teste, obviamente, individual, unitário aqui.

**[05:17]** E a gente já tem o nosso UseCase. Agora é partir para as demais implementações e depois ver o teste de integração. Então é isso aí e bora continuar.

---

← [Criando caso de uso de listagem de um genre](../m15-genre/f339-m15-a07-criando-caso-de-uso-de-listagem-de-um-genre.md) · [Criando o unit test do repositório de genre](../m15-genre/f339-m15-a09-criando-o-unit-test-do-repositorio-de-genre.md) →
