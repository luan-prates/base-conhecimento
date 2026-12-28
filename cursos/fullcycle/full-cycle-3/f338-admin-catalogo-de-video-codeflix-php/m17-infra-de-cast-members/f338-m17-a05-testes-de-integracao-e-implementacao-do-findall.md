---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infra de cast members"
aula: 5
titulo: "Testes de integração e implementação do findall de cast members"
duracao: "05:08"
status: transcrita
conteudo_id: 8146
video_id: "37b3f78c-c6e5-43f6-b660-223295b2b85f"
temas: []
---

# Testes de integração e implementação do findall de cast members

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infra de cast members](f338-m17-infra-de-cast-members.md)

← [Testes de integração e implementação do findbyid de cast members](../m17-infra-de-cast-members/f338-m17-a04-testes-de-integracao-e-implementacao-do-findbyid.md) · [Testes de integração e implementação da paginação de cast members](../m17-infra-de-cast-members/f338-m17-a06-testes-de-integracao-e-implementacao-da-paginacao.md) →

## Transcrição

**[00:00]** Agora então nós vamos testar o nosso find all e também fazer o teste para ele. Então vamos começar primeiramente pelo nosso teste. Então temos aqui o find all. Para a gente conseguir fazer um teste aqui, a gente poderia até testar dois casos. Um, por exemplo, onde eu tenho vários dados no banco e um que eu não tenho nada. Então vamos fazer primeiramente um teste find all empty. Para ver se tem algum bug. Que interessante, porque é pela experiência própria. Eu já peguei muitos erros quando você está fazendo o teste e desenvolvendo. Você tem muitos dados no banco e quando não tem nada gera bugs. Então vamos testar primeiramente com o DB empty. Então o que eu vou fazer aqui? Eu pego o nosso módulo, o nosso repositor, repositor, no find all.

**[00:59]** O find all para a gente retorna simplesmente um array. Não precisa verificar se retorna um array, já que a própria assinatura do método já garante isso. Eu posso verificar aqui. Diz assert count. Quanto que eu esperava? Esperava que não deu nenhum registro. E aqui eu passo o nosso intervalo. Então eu pego o response, retorna um array e passo simplesmente o nosso response. Seu roda obviamente não vai passar. Não passou, não tem que passar mesmo. E agora eu vou então implementar ele para passar. Então eu pego o nosso giz, módulo, get, para retornar todos os itens. Mas não é só isso, porque tem a questão dos filtros, do order, que a gente tem que aplicar também.

**[01:50]** Marquei de task members.pb para seguir o mesmo padrão. Então aqui eu vou utilizar primeiramente o nosso filter. Vou passar aqui um ar com a função de Robert. Dá até para explorar aquele fn, etc. Mas ainda estou acostumado com aquilo, vou deixar o padrão mesmo. Beleza, e aqui eu vou filtrar pelo filtro.

**[02:43]** Lembrando que esse filtro chega com um valor de NULL. Porque o Laravel, pessoal, acho que eu não comentei isso durante o curso. Se olhar aqui, ele tem um middleware que ela aplica para o default. Se olhar dentro de HTTP, que é a Arnaud aqui. Tem esse middleware que converte em empty strings para NULL. Ele converte automaticamente em strings para NULL. Então esse aqui chegou NULL para a gente. Uma curiosidade mesmo. Agora eu faço um carry. Agora eu vou filtrar pelo name, por exemplo. Vou utilizar o like. E aqui eu vou pesquisar tanto no início quanto no final. A nossa palavra de pesquisa é filter.

**[03:33]** Perfeito, o filtro está criado. Como está bem simples, eu posso achar uma única linha. Vou clicar no order também. Então, order by. Vou ordenar pelo nome. E aí é o nosso order. Perfeito, então nós temos aqui uma collection. Eu não posso acertar na collection, retorna uma array. Agora eu faço um return. Return data to array. E é isso. Vamos olhar aqui o teste de novo. Passou. Maravilha.

**[04:18]** E agora eu fiz um novo teste. Porém agora eu vou fazer com dados. Confine all. Agora eu vou inserir uma série de castmembers. Castmembers. Ok. Model. Packer. Count. Vou inserir agora 50. Perfeito. Então agora eu espero que a quantidade seja 50. Posso passar 50 aqui ou poderia também usar um count neste cara. E passou de primeira. Isso aí e bora para o nosso próximo teste.

---

← [Testes de integração e implementação do findbyid de cast members](../m17-infra-de-cast-members/f338-m17-a04-testes-de-integracao-e-implementacao-do-findbyid.md) · [Testes de integração e implementação da paginação de cast members](../m17-infra-de-cast-members/f338-m17-a06-testes-de-integracao-e-implementacao-da-paginacao.md) →
