---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 17
titulo: "Implementando o endpoint de listagem"
duracao: "06:07"
status: transcrita
conteudo_id: 9172
video_id: "dd23f1a7-a749-43a2-bbcd-0557621b01e9"
temas: []
---

# Implementando o endpoint de listagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Primeiro teste do endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a16-primeiro-teste-do-endpoint-de-listagem.md) · [Testando a lista vazia no endpoint de List](../m14-castmembers-api-interface-adapters/f336-m14-a18-testando-a-lista-vazia-no-endpoint-de-list.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vinda a mais uma aula. E, bom, nessa aula aqui a gente vai partir, então, para implementar o nosso endpoint da listagem de Cache Members. Vamos aqui na Solution, a gente vem aqui no Source, API, aqui na API a gente tem os Controllers, vamos lá no Cache Members Controller. Beleza! Vou aqui na última, né? E, bom, a nossa listagem vai ser um HTTP GET, né? Vai ser um HTTP GET direto na rota, na rota Cache Members, então não precisa colocar nada. Eu vou avisar que ele gera a resposta, né? Produce a response type. E, aí, aqui eu vou fazer, né? Type off. O que ele vai retornar vai ser um API Response List, API Response List, aonde a gente vai ter os itens, né?

**[00:50]** Vai ser o Cache Member, Module, Output, Cache Member, Module, Output. Beleza! Bom, ok! Ele ainda está vermelho porque falta falar o status code. Status code, vai retornar 200 mesmo, então. Status 200, ok! Beleza! É isso que ele retorna. Vai ser assíncrono, né? Então vamos lá. public async task uma task de reaction result e list. Beleza! Por enquanto, sem parâmetros, né? Vamos só chamar o list. Beleza! Está reclamando aqui, né? Porque tem que retornar, né?

**[01:36]** Uma task reaction result não está retornando nada. Então, eu venho aqui, var output igual a nosso mediator .send, vou enviar aí o nosso input Ah, na verdade, esse cara aqui acaba recebendo cancelation token pelo menos, né? Então, cancelation token cancelation token Então, aqui no send, eu vou criar um novo new list cast members input e vou passar o nosso cancelation token aqui também. Belezinha! Ele está reclamando aqui porque esse cara ainda não existe Então, eu vou importar. Ainda não existe não, né? Ainda não foi importado aqui.

**[02:28]** var output. Beleza! Bom, aqui então, eu vou trazer o meu output Na verdade, eu vou dar um return já nesse caso, né? Só confirmar. Ele é um list cast members output Na verdade, eu tenho que dar o await, list cast members output Então, aqui eu posso já retornar, return ok new api response, api response list. E aí, eu pego aqui, né? Vamos ver se ele já consegue se virar só passando o nosso output aqui. Bom, sim!

**[03:18]** Esse carinha que está dando erro, o que ele está falando? Vamos ver Ele está reclamando que ele precisa de dos valores, parece. Achei que estava tudo com optional. Acho que esse cara não está com optional ainda não. Mas a gente pode colocar optional nele, né? Eu vou só confirmar se a gente fez isso. Lá no nosso, aqui por exemplo, nos nossos categories, né? A listagem no nosso categories, a gente colocou optional, né? Só confirmar aqui. É, a gente consegue construtor vazio aqui, está com optional. Então, vamos criar um optional aqui também para o nosso input, list cast members input, ok? Bom Belezinha, aqui quando eu passo, né? Ou eu posso não passar nada e ele vai criar tudo E aí, se eu não passo nada, o que ele vai criar aqui vai ser page 1 per page 15, search vazio, search vazio direction vai ser search order ask. Então, isso. Quando eu não passo nada, ele coloca tudo aqui o default, ok?

**[04:42]** Bom, vamos ver então Agora sim, ele aceitou aqui o default, né? Poderia fazer aqui também, sabe para ficar melhor? Daqui a pouco a gente vai precisar. var input igual e aí a gente cria o nosso input Beleza, aqui vai ser input e aqui vai ser nosso carinha. Show? Então, vamos ver aí se vai funcionar isso aqui até o jeito que está aqui, né? Vamos pegar aqui o teste, o lixo que deu erro, vamos mandar lá novamente e ver se vai funcionar belezinha. Está inserindo alguns itens e está puxando a listagem para ver se a listagem bate. Cinco itens, na verdade, né? Está inserindo cinco itens, gerando a listagem e verificando se a listagem bate, se a resposta deu certinho Vamos confirmar. Ok, vamos lá Vamos lá Dando e belezinha, poxa, passou já, foi até bem tranquilo aí, né? Então, perfeito nosso primeiro teste da listagem que era só cadastrar alguns itens ali, alguns cache members, bati ali sobre os canais de listagem, listou verificou se a listagem bate com o que eu cadastrei e está batendo. Então, tudo certo aí o nosso primeiro passo aí, testando o nosso endpoint de listagem, beleza?

**[06:02]** Bom, muito obrigado por estar comigo nesta aula e até a próxima. Abração. Valeu

---

← [Primeiro teste do endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a16-primeiro-teste-do-endpoint-de-listagem.md) · [Testando a lista vazia no endpoint de List](../m14-castmembers-api-interface-adapters/f336-m14-a18-testando-a-lista-vazia-no-endpoint-de-list.md) →
