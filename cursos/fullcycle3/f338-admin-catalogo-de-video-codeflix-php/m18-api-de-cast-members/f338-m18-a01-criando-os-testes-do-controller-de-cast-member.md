---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Api de cast members"
aula: 1
titulo: "Criando-os-testes-do-controller-de-cast-member"
duracao: "04:53"
status: transcrita
conteudo_id: 8150
video_id: "c1b3e4b4-7a09-4aab-bb0a-2c6f81ef6100"
temas: []
---

# Criando-os-testes-do-controller-de-cast-member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Api de cast members](f338-m18-api-de-cast-members.md)

← [Testes de integração e implementação do delete de cast members](../m17-infra-de-cast-members/f338-m17-a08-testes-de-integracao-e-implementacao-do-delete-de.md) · [Criando-o-controller-de-cast-member](../m18-api-de-cast-members/f338-m18-a02-criando-o-controller-de-cast-member.md) →

## Transcrição

**[00:00]** Então agora o que nós vamos fazer neste módulo? Eu vou criar o meu controller de Cast Member e vou criar os testes. Não vou criar os testes do zero, a gente pode aproveitar aquilo que a gente já fez lá em categorias, porque é algo bem semelhante, muda pouca coisa. Então, pra facilitar o nosso lado aqui, obviamente, se você quiser fazer tudo do zero, basta simplesmente ver aquilo que a gente já fez lá no módulo de categoria e replicar aqui. E testa e ressalva, então você vai vir aqui dentro de testes, features, temos aqui app, http, controllers, temos este teste aqui, justamente o teste de categoria, o botão de ctrl shift s, vou salvá-lo com o nome de Cast Member ControllerTest, obviamente também se você quiser fazer algo como a gente fez lá no nosso módulo, ou seja, algo gênero que você aproveita pra testar controllers diferentes, é interessante também, pode ser interessante. Então, a gente vai em categoria, o nome ctrl h, separar maiúsculas por minúsculas e colocar Cast Member.

**[01:08]** Feito, onde tiver categorias, eu vou colocar Cast Member, que é o nome da tabela. Onde tiver categoria minúscula, eu vou colocar Cast Member. Pra dar um QML Case. Agora dar uma conferidinha, pra ver como que ficou. Obviamente, a Castle Slash ainda não existe, tudo mais. Feito o Cast Member, esse que a gente usa aqui, a gente usa o Case, um por um, pra ver se tá certinho.

**[01:56]** Se o List tá certo, o Category tá certo, o List... O List não é assim? O List sim, eu vou botar ok. Vou update, ok. Colocar o nome do List. Aqui tá com o nome de List Categories. Onde tiver categorias, ctrl h, eu vou colocar Cast Member. Agora, se eu abro ele aqui, ó. Assim. Deixa eu botar aqui a nossa verificação. Aqui tá ok, a gente tem que criar esse nosso Cast Member, o Update Cast Member. Se usa o Case tá certo.

**[02:47]** Ok, ok. E, o que mais a gente tem que mudar aqui? Vamos ver o item por item. O Serato tá certo, onde a gente cria aqui o nosso Controller, o List Controller. O Repositor também. Ok. Temos o nosso Test Index. Aqui, pra cada ação nova, a gente tem que passar o Name, pra passar pelas ações, e o Type, que são as informações obrigatórias. Aqui eu vou passar um tipo 1. Vamos ver o próximo. O Update. Também vou passar o Type, embora eu não vou brigar pra passar isso. E, ok.

**[03:37]** O Teste tá ok. Acho que tá ok, né. Isso desmonta quando você copia dessa forma, que aí você não sabe se tá ok ou não. Beleza. Então, agora o que é que eu vou fazer? Vou criar o nosso Controller. Simplesmente pra parar de dar erro aqui. Vou dar um CTRL J. PHP Item 0x02.Controller. Nosso Controller que tá andando no Namespace API. Cast Member Controller. Aqui já vai parar de dar erro. Parou. Vamos atacar o nosso próximo erro, que é justamente o nosso Store. Vamos fazer isso por aqui. CTRL J. PHP Item 0x02. Request. Store. Cast Member Request. E temos o Update também. E, parou de dar erro.

**[04:30]** Obviamente, se eu rodar, ainda pode ter erros. Se eu rodar aqui, tem uma série de erros. E tá certo, tem que ter erros mesmo, porque a gente não fez implementação nem nada, não tem nenhuma implementação. Aí depois, se a gente fizer implementação na próxima aula, a gente fez o teste agora, na próxima aula a gente faz a implementação, aí já tem que passar. Então é isso aí, e bora pra nossa próxima aula.

---

← [Testes de integração e implementação do delete de cast members](../m17-infra-de-cast-members/f338-m17-a08-testes-de-integracao-e-implementacao-do-delete-de.md) · [Criando-o-controller-de-cast-member](../m18-api-de-cast-members/f338-m18-a02-criando-o-controller-de-cast-member.md) →
