---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 21
titulo: "Implementando e testando a paginação"
duracao: "10:48"
status: transcrita
conteudo_id: 13206
video_id: "fe761513-8297-485b-a53a-e534a0e85d86"
temas: []
---

# Implementando e testando a paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Implementando e testando o filtro](../m09-camada-de-infra-de-planos/f340-m09-a20-implementando-e-testando-o-filtro.md) · [Refatorar o repositório para retornar a página atual](../m09-camada-de-infra-de-planos/f340-m09-a22-refatorar-o-repositorio-para-retornar-a-pagina.md) →

## Transcrição

**[00:00]** Então, continuando a nossa saga de testes aqui e implementações, o que a gente vai fazer agora neste cara? A gente tem que fazer também a questão do page, ter um page. Eu vou clicar aqui no order, o order eu não vou chegar a testar, se você quiser testar, pode testar. Então, order by o filtro, ou seja, eu vou ordenar pelo nome. Já está aqui. Beleza. Ok. Posso rodar o meu teste para ver se não quebrou nada. Então, eu já vou fazer este commit aqui. Ok. Se você quiser, poderia utilizar o menu, porque ali no menu você tem as opções de ordem.

**[00:53]** Seria uma alternativa. Ok. Então, agora vamos para o nosso próximo. Aqui eu vou implementar o testante. Antes de implementar, eu vou fazer o teste falhar. É importante a gente ver se o teste está falhando, ver se realmente está pegando. Teste. Outro teste aqui, se você quiser isolar ele, porque ele é bem grande, pode isolar também. Solta. Regineixe. Bif, com, feixe. Beleza. Então, aqui eu vou criar 100 registros.

**[01:39]** Para a gente fazer a nossa brincadeira. Agora, eu chamo o repositório, deixa eu copiar daqui de cima, para ficar mais fácil. Vou copiar daqui, por exemplo. Vou pegar este que está com 15, deixar o total de 15. Vou copiar daqui de cima, para ele ficar mais inteiro. As expects. Basicamente, vou copiar aqui também. Neste primeiro teste, eu vou simplesmente, validar. Pagina 2. Total per page, eu vou deixar com 15.

**[02:27]** Vamos tentar retornar 15 itens. O total aqui é 100. A última página, 7. A primeira página, é 2. Não, a primeira página continua sendo 11. Next page. A última página, 7. Não, a primeira página continua sendo 11. Next page, passa a ser 3. E o previous page, 1. Eu poderia ter algum método para retornar o current page. Vamos implementar isso. Vai ser interessante, um current page ali. Agora faz um sentidozinho, ter este current page. E a gente faz isso. Então, aqui eu vou testar.

**[03:12]** Vai falhar. Espero que falhe mesmo. Se alguma coisa errada não está certa. Falhou. Somente aqui no next page. No 2, a gente espera um 3. Agora que a gente aplica. Retorna todas as colunas. O nome do parâmetro é page. Vai retornar. Eu estou filtrando pela página. Agora sim. Vamos ver se passa. Espero que passe. Ainda não passou. Porque aqui retornou 16. First page. Vamos lá no nosso adapter.

**[03:58]** Para ver se não ficou alguma coisa errada. Porque, teoricamente, o first page. Página seria 1. Vamos lá. Adapter. Vem aqui no nosso first page. First item. Vou dar um dd aqui. Só para ver o que está retornando neste cara. Retornou 1. Ah, porque está passando outros testes. Então, o que a gente faz para conseguir testar apenas este aqui? Tem que ir em 1 only. Retornou 1. Perfeito. Vamos ver.

**[04:44]** Passou 16. Vamos ver o porquê. First item. Retrás aqui. O número. Primeiros itens. Slice. Então, o que a gente pode fazer? Posso fazer o seguinte. First page. O retorno. 1. Ou 0. Certo? Então, basicamente, vamos fazer isso. Vamos fazer aqui uma modificação. Porque depois a gente vai precisar implementar aqui o current page. É.

**[05:30]** E ter que copiar daqueles exemplos que eu já tenho. Seria mais fácil para a gente. Então, basicamente é isso. Então, se tem a first page. O retorno. 1. Ou 0. E já vai atender. E. Falhando. Vai dar um erro aqui. Quando que o nosso? Existe. E. Estou testando apenas este. Certo. Mas onde é que eu utilizo aqui? Range.

**[06:22]** Para facilitar, o que a gente pode fazer? Eu venho aqui e removo todas as sessões. Apenas essa aqui. Aí desfazendo aqui aos poucos. Aumentando aqui na realidade. Mais fácil. C. Comand C. Ok. S. Page, que é o que a gente tem aqui. E. Page, que é o que a gente teve um problema agora. Mas o que a gente teve problema foi outro. Page.

**[07:11]** Perfeito. Next page. Interessante. Ok. E o previous page. É o que a gente está testando agora. Ele que está dando o erro. Deu um erro aqui. No nosso. O range não existe. A gente fica aqui. E retorna. Se esse valor. For. Igual. No. Retorna no. Ou retorna em um.

**[08:04]** Na realidade esse first page não existe. Acabei criando ele aqui. Dando o mesmo erro. Vou dar um dedo aqui para ver. Para ver. O que esse cara está pegando. Retornando 16. Como está retornando 16. Ele não bate no número. Então ele vai retornar 1. Eu faço. Aqui vamos ver. Ok.

**[08:52]** Então o retorno deste método aqui. Na realidade. E está certo. First page. De novo. Meu erro na realidade está no previous page. Eu estou mexendo no lugar errado. Previous page. E está errado. Porque não encontrou o current page. Esse current page. O erro na realidade está aqui. Vou tentar verificar. Se as alterações que eu fiz ali em cima.

**[09:37]** Não estão quebrando as coisas. Porque aqui. Nesse current page. Ele retorna no. Então. Ele retorna no. Aqui ó. Esse current aqui que não está encontrando. Então current page. O erro está aqui na realidade. Page. Pequenos detalhes aí. Que fazem diferença gigantesca. Ó. Passou. Algo tinha passado batido. E depois a gente só pega com testes. Bom. Então isso aqui já está tudo ok. Eu vou remover isso aqui.

**[10:22]** Para ver se não quebrou os outros testes. Por isso que a questão do teste é importante. Como a gente fez uma refatoração. Essa aqui é super importante. Vai ter um autocoplamento em cima dela. Como a gente tem um teste. Para a gente que continua tudo ok. Olha só. Continua tudo passando com sucesso. Então as alterações que a gente fez. Não quebrou outras coisas. Que já estavam funcionando. Isso aí. E bora continuar.

---

← [Implementando e testando o filtro](../m09-camada-de-infra-de-planos/f340-m09-a20-implementando-e-testando-o-filtro.md) · [Refatorar o repositório para retornar a página atual](../m09-camada-de-infra-de-planos/f340-m09-a22-refatorar-o-repositorio-para-retornar-a-pagina.md) →
