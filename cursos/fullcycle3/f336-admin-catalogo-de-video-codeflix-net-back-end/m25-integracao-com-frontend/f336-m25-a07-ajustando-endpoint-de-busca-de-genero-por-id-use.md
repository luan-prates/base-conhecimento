---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Integração com frontend"
aula: 7
titulo: "Ajustando endpoint de busca de Gênero por Id - Use-Case"
duracao: "09:13"
status: transcrita
conteudo_id: 11383
video_id: "5a8a6d65-8edd-4a0a-bbc6-5446359970c2"
temas: []
---

# Ajustando endpoint de busca de Gênero por Id - Use-Case

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Integração com frontend](f336-m25-integracao-com-frontend.md)

← [Ajustando endpoint de busca de Gênero por Id - Testes](../m25-integracao-com-frontend/f336-m25-a06-ajustando-endpoint-de-busca-de-genero-por-id.md)

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula do nosso curso. E bom, agora que nós já atualizamos todos os testes para o use case de getGenery, ou seja, busca de gênero pelo ID, nós podemos trabalhar de fato no use case. Vou abrir a Solution Explorer, vou navegar até o projeto application, até a pasta use cases, genery, getGenery e o arquivo getGenery. Nós já temos a categoria repository, que nós adicionamos na aula anterior, e que eu farei o seguinte, ao invés de retornar diretamente genery model output from genery, eu vou atribuir o resultado dessa operação a uma variável output, e ao final aqui eu vou dar um return output. E agora nós precisamos adicionar as operações para obter o nome das categorias, beleza? Nós faremos o seguinte pessoal, if output categories count for MarioDick0, e aí sim nós precisamos fazer a busca das categorias, porque se não tiver nenhuma categoria relacionada, não faz sentido a gente chamar o repositório como uma lista vazia.

**[01:04]** Beleza, nós teremos aqui um categories, e nós atribuiríamos a essa categories a chamada do nosso repositório. Então vamos lá, categories repository, getListByIDs, perfeito? E aqui nós vamos passar a output, output categories, aí nós precisamos fazer a projeção simplesmente dos IDs. Então nós vamos dar um select aqui, xxid, e nós precisamos dar um toList, porque esse, precisamos? Vamos verificar aqui, precisamos, né? Essa lista de IDs aqui, esse enumerable de IDs na verdade é uma lista, então nós não podemos retornar diretamente o enumerable, nós precisamos converter para uma lista.

**[01:55]** E agora nós vamos também passar o cancelation token, como é de praxe. Perfeito, vamos só dar uma quebra de linha aqui. E aqui pessoal, para facilitar um pouquinho, eu vou fazer o seguinte, eu vou transformar essa lista de categorias num dictionary, então eu vou colocar entre parênteses, né? Entre parênteses toda essa operação, vou adicionar uma quebra de linha e vou dar um toDictionary, onde a chave do meu dicionário será o ID da categoria. E perfeito, então agora fica bem simples, porque agora basta eu fazer um forEach para cada uma das categorias dentro de Output Categories. Beleza? E eu posso fazer a seguinte atribuição, Category.Name é igual a Category, ou na verdade Categories, e que a chave nós vamos passar CategoryId, e nós vamos referenciar a propriedade Name.

**[02:57]** E pronto pessoal, inclusive nós podemos até remover aqui essas chaves, né? Nós podemos remover as chaves porque nós temos simplesmente uma linha. E beleza, vamos dar um build aqui na nossa solution, eu acho que é isso. E agora nós precisamos executar os testes que nós alteramos na aula anterior para verificar se tudo está funcionando conforme nós estávamos planejando, né? Vamos abrir aqui o teste Explorer, e vamos dar um Run All. Como nós sabemos que esses testes demoram um pouco para serem executados, principalmente os testes end-to-end, eu vou pausar a gravação do vídeo, e daqui a pouco nós voltamos. E após pouco mais de um minuto e meio, nós temos que todos os testes foram executados, porém nós já podemos verificar que houve um teste que falhou, um teste unitário.

**[03:45]** Vamos navegar até esse teste, é o teste GetGenry, e aqui nós podemos visualizar as mensagens de erro. Nós temos System Arguments No Exception, Value Cannot Be Null. Vamos navegar até a linha que originou esse problema, nós fomos direcionados para o Use Case, e nós temos aqui na linha 29 a chamada ao repositório, e em seguida a transformação dessa lista retornada em um Dictionary. Provavelmente vocês já identificaram o problema, talvez vocês tenham visto isso na aula anterior, mas acontece que aqui no nosso teste, nós não configuramos o nosso mock para retornar a lista de categorias. Então vamos trabalhar nisso agora mesmo. Vamos fazer o seguinte, eu gostaria simplesmente de alterar esse método aqui, GetExampleCategoriesList, para ele retornar uma lista, tá bom?

**[04:34]** Melhor nós fazermos assim, porque dessa forma nós evitamos que esse select aqui seja chamado mais de uma vez, né? Nós temos aí o comportamento de meio que Lazy Loading dos Enumerables, então nós vamos dar um ToList aqui para fazer o Evaluate desse Enumerable. Perfeito, vamos voltar. Agora nós temos aqui esse ExempleCategories como uma lista, um List de Categories, aqui nós temos as categorias relacionadas, e aqui pessoal, eu gostaria de adicionar uma linha após o GenryRepositoryMockSetup para o CategoryRepositoryMockSetup, e nós vamos configurar o método GetListByIDs, tá? Nós vamos configurar esse mock para qualquer lista de Guide, perfeito?

**[05:27]** E para qualquer SelectionToken. Beleza! Quando esse método for chamado, nós precisamos retornar de forma assíncrona o ExempleCategories. E é isso. Não precisamos alterar mais nada. O que nós podemos fazer é simplesmente vir aqui na aba Tests Explorer e executar novamente esses dois casos de teste aqui, GetGenryThrowAndNotFound, e nós podemos ver que os dois testes foram executados com sucesso, então tudo está ok. E agora para finalizar, nós vamos rodar a nossa aplicação. Nós temos o FrontEnd aqui rodando, né? Eu estou com ele rodando aqui no Visual Studio Code.

**[06:14]** Eu vou abrir no nosso navegador uma aba do navegador para que a gente consiga navegar até a aplicação. Nós sempre rodamos em local roxo e 3000, a aplicação React. Beleza! Nós vamos ter um problema aqui, porque muito provavelmente a nossa aplicação ainda não foi inicializada. Vamos esperar que ela se inicialize. Beleza! A aplicação já foi inicializada. Tem aqui o Swagger aberto. Perfeito! Vamos navegar até o FrontEnd novamente. E nós temos um erro em carregar as categorias. Vamos tentar navegar até Gêneros. Vamos dar um F5 aqui na aplicação. Beleza!

**[07:01]** Eu vou precisar logar novamente, sem problemas. Vamos logar com o usuário Admin. Beleza! Vamos navegar até Gêneros. Gêneros. Perfeito! Agora, se nós clicarmos aqui no Gênero Terror, nós podemos ver que a categoria agora está com o nome correto. E agora nós temos a categoria e o gênero funcionando perfeitamente. Beleza, pessoal? Só uma última coisa que eu gostaria de testar aqui com vocês é a parte de autorização. Vamos fazer o logout da aplicação. E agora nós vamos logar com outro usuário, né? Nós estávamos logando com o usuário Admin. Porém, nós criamos também o usuário Classifier, caso vocês não se recordem.

**[07:48]** Esse usuário possui acesso simplesmente a categorias e gêneros. Então, nós vamos logar com esse usuário. Opa! Vamos verificar aqui. Provavelmente o título ia ser errado, sim. Vamos navegar até Cast Members. E opa! Nós temos um erro. Se nós abrirmos o console, nós vamos verificar um 403, que era o que nós estávamos esperando. Se nós navegarmos até Categorias, nós temos a listagem acontecendo com sucesso. Se nós navegarmos até Gênero também, a listagem acontecendo com sucesso. E vídeos, nós temos um erro. E aqui o status code 403, conforme nós esperávamos. Beleza, agora nós vamos também navegar, fazer a navegação com outro usuário. Nós vamos aqui acessar o usuário vídeos, né? Se eu não me engano, é o usuário com acesso tanto a Cast Members como a vídeos.

**[08:37]** Perfeito. Nós vamos navegar até Categorias, e nós temos aqui um erro, né? Um erro 403 para Categorias, conforme esperado. Já Cast Members, nós conseguimos listar, conseguimos acessar com sucesso. Gêneros, outro erro, outro 403. E vídeos, nós conseguimos listar. Nós temos os vídeos aqui criados, inclusive um vídeo que eu criei como teste anteriormente. Vocês podem ver aqui Gêneros, Categorias funcionando com sucesso. É isso, pessoal. Agora a integração com o FrontEnd, de forma geral, está tudo certo, está tudo ok. Eu espero que vocês tenham gostado. Vejo vocês na nossa próxima aula.

---

← [Ajustando endpoint de busca de Gênero por Id - Testes](../m25-integracao-com-frontend/f336-m25-a06-ajustando-endpoint-de-busca-de-genero-por-id.md)
