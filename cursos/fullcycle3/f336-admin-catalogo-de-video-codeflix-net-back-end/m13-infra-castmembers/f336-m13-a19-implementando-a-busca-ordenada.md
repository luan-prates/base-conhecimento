---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 19
titulo: "Implementando a busca ordenada"
duracao: "03:12"
status: transcrita
conteudo_id: 8977
video_id: "9f29f548-0eb3-4020-82b2-4a98a2d083dc"
temas: []
---

# Implementando a busca ordenada

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste de busca ordenada](../m13-infra-castmembers/f336-m13-a18-teste-de-busca-ordenada.md) · [Setup para os testes de integração dos UseCases](../m13-infra-castmembers/f336-m13-a20-setup-para-os-testes-de-integracao-dos-usecases.md) →

## Transcrição

**[00:00]** Opa, fala pessoal. Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, vamos lá então implementar a questão da ordenação lá no nosso repositório. Vamos ver aqui, eu vou abrir o nosso repositório. Aqui tem o source. Nossa infra, né? Repositório. Ok. E aqui temos o nosso Cache Member. E aqui a gente pode pegar uma base também no Category, né? Se vier no Category aqui, eu tenho um método que adiciona o AddOrderToCarry. E aqui, se a gente reparar, eu dou um Carry, é AddOrderToCarry. Passo o Carry, InputOrderBy, Input, e assim por diante. Então o que eu farei, como tanto o Cache Member como o Category é similar ali um pouco, né?

**[00:46]** A ordenação vai ser por nome, vai ser por data de criação e por ID. Então eu consigo dar um Ctrl C nesse carinha. Aqui no nosso Cache Member Repository, eu vou vir aqui então. Esse carinha é privado, né? Private, ok. AddOrderToCarry. E CarryAble, aqui na verdade é o nosso Cache Member, né? Cache Member Carry, ok, tudo aqui. E o Return, na verdade, também é um Cache Member Carry. Se a gente vir aqui, até que não precisa mudar nada, né? A gente tem aqui já, realmente já, tem o Name, tem tudo certinho. A gente realmente não precisa mudar, né? A gente vai precisar somente usar esse cara, AddOrderToCarry aqui. Então, ok.

**[01:35]** Eu vou fazer a ordenação antes de eu continuar aqui, então. Carry igual, AddOrderToCarry, passa Carry aqui. Também, o nosso OrderProperty vai ser o InputOrderBy e o Order vai ser o InputOrder, ok? Então, em tese, é isso que a gente precisa, que esse carinha aqui está fazendo isso já, né? Ele está pegando ali e dando aquela ordenada de acordo com o que eu passei no Order e no direcionamento da ordem, né? Se é para ordenar ascendente ou decrescente. Vamos ver se agora passa o nosso teste. Vou pegar aqui, vou vir aqui no nosso carinha e dar um Run, que é para verificar a ordenação. Vamos ver.

**[02:27]** Está aí, todos passando, né? Ok? Então, agora só para a gente verificar novamente, eu vou rodar tudo aqui que tem a ver com o nosso repositório de Cache Member e vamos ver se continua tudo passando bonitinho. Beleza, todos passaram, ok? Então, bom, esse aí era o nosso último item aí do Search, da busca, da listagem. Então, agora está tudo certinho, pelo menos o nosso repositório está perfeito aí. A gente terminou o Get, o Insert, o Update, o Delete e a listagem. Então, agora a gente, nas próximas aulas, vai partir para os Use Cases, os testes integrados dos Use Cases. Beleza? Bom, espero que vocês tenham gostado. Muito obrigado por assistir. Até a próxima. Abração. Valeu.

---

← [Teste de busca ordenada](../m13-infra-castmembers/f336-m13-a18-teste-de-busca-ordenada.md) · [Setup para os testes de integração dos UseCases](../m13-infra-castmembers/f336-m13-a20-setup-para-os-testes-de-integracao-dos-usecases.md) →
