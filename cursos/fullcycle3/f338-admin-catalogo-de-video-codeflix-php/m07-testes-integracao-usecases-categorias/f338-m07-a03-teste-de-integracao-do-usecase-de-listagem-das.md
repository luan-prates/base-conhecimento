---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes integração usecases categorias"
aula: 3
titulo: "Teste de integração do usecase de listagem das categorias"
duracao: "10:10"
status: transcrita
conteudo_id: 7744
video_id: "4114d2f9-7e1b-4822-b23a-d3fcf54b84ab"
temas: []
---

# Teste de integração do usecase de listagem das categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes integração usecases categorias](f338-m07-testes-integracao-usecases-categorias.md)

← [Teste de integração do usecase de deletar](../m07-testes-integracao-usecases-categorias/f338-m07-a02-teste-de-integracao-do-usecase-de-deletar.md) · [Teste de integração do usecase de listagem de categoria](../m07-testes-integracao-usecases-categorias/f338-m07-a04-teste-de-integracao-do-usecase-de-listagem-de.md) →

## Transcrição

**[00:00]** Próximo teste de integração então é justamente o que vai listar as categorias, a gente vai validar esse cara aqui agora, criar um teste de integração pra ele ele é um pouquinho mais complexo então a gente vai trabalhar nele, ok, vamos criar o teste pra esse cara vamos clicar no ctrl-j aqui, clica no meu bash, coloca pra cima e vamos criar aqui o nosso list categórias bastante atenção no nome aqui porque temos um list categórico, vou listar uma categoria específica e vai ter o que vai listar todas, list categórias ok o nosso teste criado, atualiza aqui como novamente vou só copiar os outros aqui só pra adiantar e essa parte daqui é onde a gente cria a nossa instância do repositor esse cara, o meu model aqui a gente vai ter o nosso list categórias, use case, vamos postar ele, confirmo que ele se importou certinho, importou aqui, o que ele recebe? ele recebe um list, categórias input.json

**[01:45]** aqui são as opções de filtros a equipamentos de jogo, são as opções de filtros, eu não preciso passar nenhuma, só porque eu preciso receber uma instância disso ok, não vou passar nada, vou deixar até em line aqui e o que a gente pode fazer? eu vou testar dois casos, vou testar um que vai estar empty é interessante a gente fazer esse teste, porque muitas vezes a gente implementa e o dados com, ou seja, um retorno com dados tem um comportamento, retorno sem dados tem outro comportamento especialmente em teste indicando que a gente pega mais isso um list empty, então não tem nenhum registro, logo tem um return aqui, ele retorna um list categória output.jo então, se eu pego o itens dele, ele está vazio, um array vazio tudo livre, ele passa um array e tudo mais, tem dois atendidos, cluster, count então o esperado aqui é que tenha zero e que eu passo o intervalo, então vou pegar o nosso response itens, vai ser um array vazio, temos isso, vou duplicar esse método, acho que eu já dei o primeiro ctrl-r, opa, não passou, por que, por que, por que, first page

**[03:32]** olha, pegou um erro aqui, interessante isso, vai ter gente que vai esquecer isso também, para saber porquê observe que está falando aqui lá no nosso presenter, no dispositivo do presenter nem sei como o nosso teste de integração lá não pegou isso, porque a mesma coisa passou a bater vou fazer o máximo de testes possível, veja que ele espera um tipo inteiro embora só o quebrado aqui, mas retorna um tipo null, lá no nosso first page obviamente não tem um first page, veja que o teste aqui está vazio então, vamos lá no nosso presenter, na implementação e corrigir isso vamos entrar no nosso repositor, append app, repositor, estou jogando o nosso presenter está acabado, eu vou jogar no append app mesmo, e o first item, cadê aqui?

**[04:27]** deu erro lá, e esse daqui, cadê, cadê, cadê, first page, né e esse cara que está retornando null, posso verificar que se ficou null, retorna 0 e eu posso fazer o mesmo para os outros também, para evitar erro last page, retorna 0, current page, se não tiver nada, se for null, retorna 0 second page, mesma coisa, null, mesma coisa, não sei se os caras aqui retornam a front de alguma forma ou retornam a null, ou como vai ter esse valor para 0 total, vou fazer a mesma coisa, e o items vai retornar um array vazio acredito que a gente resolveu o erro, pegou o bug, ctrl alt r, rodei, passou, perfeito, maravilha então a gente pegou um bug, adoro quando isso acontece, melhor restaurar o erro agora nos tests que depois, quando tiver tudo lá, com o usuário em produção, aí fica pior então para a gente fazer um teste onde os dados não são vazios, vou usar um lixo, all acredito que é certinho, lembrando que eu podia ter jogado aqui para um setup onde a gente não duplicaria esse código, mas não tem problema, tranquilo ele é para criar meu use case e tudo mais, estou repetindo os dois métricos aqui está me incomodando, vou utilizar isso vou colocar um ctrl x nisso

**[06:24]** eu não vou esquecer o retorno não, o retorno é onde o código retorna eu coloco para cá, e eu já retorno isso então agora, aqui, eu crio a nossa response use case, vai receber create use case o mesmo eu faço aqui, e o mesmo eu faço aqui para testar, eu venho nesse métrico aqui, ctrl alt r, vou continuar passando e agora nesse caso aqui, a gente faz o trabalho só nele, então eu vou criar várias categorias categorias db, nosso model, sector, vou criar aqui agora 20 categorias agora a minha quantidade está em 20 categorias, vou verificar agora se tenho um total de 20 eu posso até verificar aqui, fazer um count nisso, verificar de número vamos esperar um total de 20, aqui a gente verifica se tem realmente 20 ctrl alt r, voltei, não passou, vamos ver porque, erro na limite 8 deixa eu ver se está paginando, está paginando, a gente está chamando o nosso paginate

**[08:06]** então retornar é um total de 15, vamos fazer outros testes, quero ver, até dar outras ideias vamos dar um dump nesse cara aqui, quero mostrar uma coisa interessante ctrl alt r, ctrl alt j, venho aqui no bash, vou dar aqui, se pegar e apertar em cache eles topam o fail, o problema é que a gente tem o nosso debug, veja que a gente tem todos os dados aqui o que eu posso verificar, eu posso verificar se o total que eu tenho no banco é igual ao total que eu inseri vou verificar se realmente retornou 15, porque tem que retornar 15, porque a gente tem 20 registros vamos retornar na primeira página 15, na segunda página 5, não precisa verificar página por página porque vocês entrariam mais no teste de end to end, mas perceba que a gente tem esse nível de verificação que eu posso fazer aqui, então o nosso count aqui, posso verificar se tem realmente 15 porque quando está paginado está ok, se eu tivesse inserido menos de 15 aqui, aí eu verificaria o total certinho mas agora eu faço um count, mesma coisa, um equals, o que é que é esperado aqui eu pego um count do total que eu tenho no DB, então no banco de dados eu vou ter 20 e agora a gente pega o nosso response use case e pega o total, que é o que o total tem no baterra agora sim, ctrl alt r, passou, esse aqui de cima é porque é o anterior, se eu não ctrl l, vou botar aqui

**[09:50]** ctrl alt r e está passando certinho, então está ok, está funcionando ok a gente fez os testes aqui e pegou as possibilidades, a gente validou que realmente toda a integração está funcionando e os dados foram persistidos no banco e está retornando o paginado para a gente, então esse aí é perfeito

---

← [Teste de integração do usecase de deletar](../m07-testes-integracao-usecases-categorias/f338-m07-a02-teste-de-integracao-do-usecase-de-deletar.md) · [Teste de integração do usecase de listagem de categoria](../m07-testes-integracao-usecases-categorias/f338-m07-a04-teste-de-integracao-do-usecase-de-listagem-de.md) →
