---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Camada de aplicação - Video"
aula: 3
titulo: "Camada de aplicação do Video"
duracao: "09:54"
status: transcrita
conteudo_id: 15050
video_id: "f53a722f-6932-4e78-b120-040040386337"
temas: []
---

# Camada de aplicação do Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Camada de aplicação - Video](f345-m09-camada-de-aplicacao-video.md)

← [Repositório de video e busca difusa](../m09-camada-de-aplicacao-video/f345-m09-a02-repositorio-de-video-e-busca-difusa.md) · [Organizando módulos e providers](../m10-criando-aplicacao-nest/f345-m10-a01-organizando-modulos-e-providers.md) →

## Transcrição

**[00:00]** Salve Daz, beleza? Continuamos a nossa saga, a nossa API do catálogo. Agora vamos para a parte de application ali do vídeo, dos use cases, para a gente poder finalizar essa parte. Então, nós temos aqui os seguintes casos de uso, vamos lá. Nós temos aqui, vou ver se tem alguma coisa em share, tem a parte da paginação, mas depois eu chego lá. Nós vamos poder excluir um vídeo, fazer a listagem deles e o salvamento. Vamos começar pelo mais simples aqui, que é a exclusão do próprio vídeo. Obviamente nós não vamos querer fazer a exclusão, e eu tenho até que mudar aqui, esses nomes, se você encontrar algum nome, às às vezes no repositório que eu não identifiquei, pode sentir a vontade para poder fazer uma pull request. Eu faço a consulta do vídeo, se não existe 404, e depois marco ele como excluído e faço o update dele.

**[01:04]** E aí tem obviamente o teste padrão que a gente já ficou careca de saber aqui no curso. Na hora de salvar o vídeo também nós vamos ter na verdade mais dados do que nós estávamos trabalhando com os outros. Então a diferença é justamente essa. Aí tem a validação para todos os campos. Para o caso aqui do rating. Esse é o string e tal. Vai ser validado lá pelo objeto de valor. Aí tem esse tal open. Tem que tomar o devido cuidado. Porque eu posso estar recebendo um true, um 1 e tal, então tudo isso aqui, acho que a gente já fez isso lá no primeiro microserviço, isso aqui poderia até ser uma funçãozinha para poder ser reusada, então os relacionamentos com o UID, utilizando aqui um array, que eu recebo um array e ele tem que validar cada elemento, e aí vem as informações aqui no construtor, coloca-se todas as informações e se valida, então não tem nada de novo aqui. Na hora de fazer o salvamento do vídeo, na verdade aqui seria a sincronização, que é esse conceito que a gente está trabalhando, eu consulto inclusive aqui também.

**[02:32]** Eu tenho que mudar para vídeo, vamos ver se a gente tem mais algum gênero aqui. Acho que é somente aquele. É o restante, tá? Ok, então eu faço o update se ele existir, caso contrário faço a criação. Na criação temos que fazer toda a construção ali do objeto, gerar o rating, se caso der erro já faz aqui o lançamento, poderia também consolidar com os outros aqui, aí gera ali as categorias, gêneros, cast member, faço a criação passando os parâmetros, né? Lembrar que no create eu passo as propriedades pra que ele construa o nested relacionado. A gente não constrói ele aqui, somente consolidamos os parâmetros, né?

**[03:21]** Enfim, ele vai fazer um insert lá e depois retorna aqui o id que ele está criado. Na hora de fazer a atualização, então vem cada informaçãozinha que está sendo recebida, aí depois tem a construção aqui do objeto de valor, e aí tem a sincronização com os relacionados, então a sincronização com categoria, sincronização com gênero, pega as propriedades aqui e passa, a gente nunca monta, o nested deixa sempre sobre a guarda do agregado. A gente já tinha conversado sobre isso também, mas é importante ressaltar de novo. Aqui tem a data de criação, se tiver erro, lança-se, caso não tiver, faz update. E aí para cada relacionado aqui, a gente faz a busca com os repositórios para ver se eles existem.

**[04:07]** Então nós temos aqui, além do repositório de vídeo, o category repo, genro repo, cast member repo e aqui no final só o tipo do retorno. Então aqui também mais do mesmo que a gente já viu, a mudança que vai acontecer vai ser justamente na listagem, porque justamente é algo diferente, então na hora de montar aqui o nosso input para o caso de uso, vai ter aqui o filter que recebe o title or description que inclusive dá até para colocar se a gente quisesse assim, isOptional. Ele não é opcional, mas se for passado tem que ser uma string, por exemplo.

**[04:56]** Daria para colocar algo desse tipo aqui também para pelo menos ter alguma validação e a gente não aceitar o inteiro aqui, mas não teria problema também. Esse input é idêntico que a gente viu lá no outro microserviço também, passa as informações ali de paginação que nós não vamos validar, porque o nosso search, paramos lá, faz toda a sanitização disso, e aqui o validate nested para poder validar esse alinhado. E aqui na hora de montar o nosso caso de uso, então eu recebo somente o repositório. Fácil, né? Porque eu não preciso ficar buscando em outro repositório, somente ele já vai buscar todas as informações necessárias. E aqui, inclusive, eu tenho que fazer uma coisa, porque na hora que eu criar aqui esse input, isso aqui é importante.

**[05:51]** É porque eu estou recebendo aqui as informações, eu não tenho a parte aqui de filter. Vou pegar aqui input filter. Vou pegar aqui, Input Filter. Nós não vamos querer pesquisar vídeos que não estejam publicados. Então tem que ser vídeos apenas publicados. E também nós vamos pesquisar aqui, ignorando o soft delete tá então como tudo que a gente fez ficou lá a camada de infraestrutura não tem que ficar fazendo nenhum rateio aqui, ó, fica muito fácil eu consigo pesquisar os não excluídos os publicados muito facilmente aqui é até a parte do output que a gente já tinha feito no outro microserviço também.

**[06:46]** Recebo aqui o search result, que é do tipo do vídeo search result. Faço a conversão do output mapper e depois para o pagination. Então, eu peguei o pagination do microserviço anterior. Ele vai ter ali os itens total, current page, last page, e o mapper que coloca ali os itens com as outras informações de paginação. Então, primeiro, eu converto todo mundo aqui pro meu output, eu coloquei aqui o output com todas as informações já convertidas ali pro string, né, as informações mais primordiais da linguagem. Então, o que resta é pegar aqui as informações e concatenar nesse novo objeto que vai ser retornado.

**[07:34]** Então, se faz essa conversão aqui para os itens e depois a gente converte com esse resultado aqui de paginação. Então, aí a gente fecha o nosso caso de uso. Inclusive, deixa eu até... Essa mudança que eu fiz, eu não sei se vai quebrar o teste, né? Eu acredito que não. Vamos rodar aqui o teste. Está tudo funcionando bonitinho, mas seria interessante também incluir um conteúdo que não está publicado, que está excluído, só para poder garantir que a gente não esteja retornando o vídeo que não deveria. Então, no final das contas, vamos fazer aqui o nosso npm run test barra core, source barra core.

**[08:27]** Então temos todo o nosso core já preparado. Alguns aqui ele retorna um pouco mais de tempo, então os 425 testes com 59 switches, apenas 6 segundos, isso dentro de um container docker, sem fazer mais nada de configuração de performance. Está ótimo isso aqui, concluímos essa parte então pessoal está feito você tem mais alguma coisa que eu esqueci de passar aqui o passeio output na parte de xerez o histórico interface tinha mostrado aqui na parte do mapa também o mapa dos campos é isso então está concluído que essa parte agora o que vem eu tenho certeza que vocês estão Querendo ver a parte do Kafka, né?

**[09:29]** E a parte do Kafka é uma das partes melhores Aqui do curso, porque a gente vai trabalhar Com muitas coisas avançadas, envolvendo ali Kafka Streams, essa sincronização Ela vai Abrir a sua cabeça mesmo Do que é possível fazer E de boas práticas na hora de lidar com essa captura desses eventos que estão vindo lá do outro microserviço. Então, vamos seguir a nossa saga, é isso aí e até a próxima.

---

← [Repositório de video e busca difusa](../m09-camada-de-aplicacao-video/f345-m09-a02-repositorio-de-video-e-busca-difusa.md) · [Organizando módulos e providers](../m10-criando-aplicacao-nest/f345-m10-a01-organizando-modulos-e-providers.md) →
