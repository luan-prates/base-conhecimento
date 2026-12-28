---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Integração com frontend"
aula: 4
titulo: "Ajustando base path do controller de Cast Members"
duracao: "09:07"
status: transcrita
conteudo_id: 11380
video_id: "61b5d173-2228-4292-a046-ac91d5b10b68"
temas: []
---

# Ajustando base path do controller de Cast Members

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Integração com frontend](f336-m25-integracao-com-frontend.md)

← [Ajustando o Client no Keycloak](../m25-integracao-com-frontend/f336-m25-a03-ajustando-o-client-no-keycloak.md) · [Ajustando output dos endpoints de Videos e Generos](../m25-integracao-com-frontend/f336-m25-a05-ajustando-output-dos-endpoints-de-videos-e-generos.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso, e hoje nós vamos continuar com a integração entre o back-end e o front-end da nossa aplicação. E se nós acessarmos a tela Cast Members, nós já podemos ver aqui um erro 404. Quando nós chamamos a listagem de membros de elenco, nós temos que a rota não foi encontrada, o que faz sentido porque o nosso Cast Members não possui esse underline. Se nós abrirmos o Swagger da aplicação, nós temos aqui Cast Members sem o underline, tá bom? Então nós precisamos fazer esse pequeno ajuste, vamos navegar até a aplicação, eu vou interromper a execução, e aqui pessoal, nós vamos até os Controllers, a pasta Controllers do projeto de API, nós vamos até Cast Members Controller, e aqui nós vamos simplesmente alterar de Controller para Cast Members.

**[00:46]** Pessoal, nós poderíamos procurar uma forma automatizada de fazer isso, para nós não termos que alterar aqui manualmente, mas sinceramente nós temos simplesmente esse cenário, e isso é uma coisa que não vai mudar com o tempo, então assim, eu acho que não tem necessidade de nós nos aprofundarmos aqui em procurar uma forma de resolver isso, tá? O que nós podemos fazer, até para mostrar para vocês aí uma certa customização nessa parte de rotas, é o seguinte, como vocês observaram lá no Swagger, as nossas rotas todas aparecem com letra maiúscula, da forma como nós temos aqui no Controller, né? Aparece com o C maiúsculo e o M maiúsculo, então, vamos ajustar isso, né? É uma forma de customizar, inclusive nós poderíamos tentar criar uma forma de sempre colocar em Snake Case, utilizando os mesmos recursos que eu vou mostrar para vocês aqui agora, tá?

**[01:35]** Mas nós não vamos colocar isso, porque não tem por default aqui, nós teríamos que customizar bastante coisa, tá? Nós vamos até Controller Configuration, então nós vamos abrir aqui Configurations, Controllers Configuration, e nós vamos adicionar aqui, antes de Add Documentation, as seguintes linhas de código, nós vamos dar um Services.Configure, HealthOptions, e nós vamos colocar aqui, lowercase urls4, e dessa forma lá no Swagger, todas as urls vão aparecer para a gente em lowercase. Inclusive, vocês podem dar uma olhada aqui, e podem ver que existem várias customizações que vocês podem fazer através desse HealthOptions, tá bom? Então, dêem uma olhada aí, nós vamos manter dessa forma por enquanto, e agora é claro que nós precisamos alterar os nossos testes end-to-end, né?

**[02:24]** Porque agora nós estamos chamando em uma outra rota. Então, vamos até o projeto de testes end-to-end, vamos até Cast Member, nós temos aqui a nossa feature, temos a nossa persistence, porém nós precisamos alterar em cada uma das classes de teste, uma vez que nós colocamos a rota, quando nós estamos chamando API Client. Então, eu estou aqui no Create Cast Member API Test, eu vou substituir todas as ocorrências dessa string Cast Members aqui, por Cast Members com underline, eu vou deixar selecionado aqui Courage Document, e vou dar um Replace All, tá bom? Então, nós tivemos todas as alterações, beleza? Vamos até o Delete, para o Delete nós temos algo bem similar, porém nós vamos simplesmente colocar uma barra aqui, beleza?

**[03:18]** Vamos deixar Courage Document e vamos dar um Replace All, beleza? Tivemos aqui as alterações, nós não alteramos aqui Cast Members, deixa eu verificar por quê... Ah sim, é porque nós não temos essa barra inicial aqui, na verdade ele não encontrou a string, tá pessoal? Então, vamos ajustar aqui novamente, vamos dar um Replace, agora sim, encontrou todos, vamos dar um Save All, vamos até Get Cast Members, e aqui nós temos, novamente né, vamos copiar aqui para garantir que nós vamos copiar corretamente, e vamos substituir aqui por Cast Members. Replace All, perfeito, salvando, vamos até a lista Cast Members, da mesma forma, agora nós já temos já uma string um pouquinho diferente, vamos ajustá-la, Cast Members, Replace All, 5 ocorrências, perfeito, e agora por fim nós temos a atualização, tá?

**[04:17]** De novo, vamos substituir todas as ocorrências, Cast Members, por Cast Members com underline. Trabalhinho um pouquinho chato, um pouquinho sem graça, mas é algo necessário que nós precisamos fazer, né? Beleza, nós já alteramos todos os testes de End-to-End aqui, porém nós temos também os testes de autenticação e autorização. Então, vamos abrir aqui a Autorization, Autorization Test, e nós temos aqui todas as rotas que nós chamamos para verificar os tokens válidos ou inválidos, e nós precisamos alterar aqui também, então nós vamos copiar aqui Cast Members, da forma como está definido, vamos colar aqui no Replace, e vamos simplesmente adicionar o underline, perfeito, e alterou tudo, né?

**[05:07]** Beleza, pessoal, acho que é isso. Vamos salvar todos os arquivos, vamos dar um Rebuild aqui na Solution, e após o Rebuild, pessoal, eu vou executar todos os testes, e aí eu volto com vocês para nós verificarmos se todos os testes foram executados com sucesso, tá bom? Executem os testes aí do lado de vocês também. Bom, pessoal, todos os testes executaram com sucesso, então nós vemos que a nossa refatoração funcionou, beleza, e agora, simplesmente um ponto que nós não podemos esquecer, na aula anterior nós fizemos alguns ajustes, né, lá no Kickload, no nosso client, para que a gente não perca essas alterações, pessoal, é bom que a gente faça o export do nosso Realm, tá bom? Assim como nós fizemos lá no módulo sobre Kickload. Então nós vamos abrir aqui o container do Kickload no Docker Desktop, nós vamos até Terminal, eu vou abrir aqui no External Terminal, tá, para que a gente consiga redimensionar aqui e ficar um pouco melhor de vocês visualizarem.

**[06:05]** Bom, nós temos aqui um script para exportação dos Realms, para isso nós precisamos acessar o .pt, .kickload, .bin, e nós precisamos executar o arquivo kc.sh. Vamos dar aqui um help para nós relembrarmos alguns comandos, né, nós temos o comando export aqui, então vamos dar um kc export help, e aqui nós temos as opções, né, nós temos os argumentos que nós podemos passar, como por exemplo o file, nós vamos fazer o export para um único file, não para um diretório, e nós também vamos especificar o nome do Realm que nós desejamos fazer o export, tá, então vamos lá, kc export file, nós vamos exportar para fc3-codeflix.json, para manter o mesmo nome que nós definimos no outro arquivo, e nós queremos exportar o Realm fc3-codeflix.

**[07:14]** Vamos executar, vamos verificar se o comando é executado com sucesso, beleza, nós temos aqui o export requested, e nós temos aqui que o exporting foi realizado com sucesso, né, exporting finished successfully. Nós temos alguns erros aqui, porque o kickload tentou fazer a reinicialização do serviço, mas não era necessário, então acabou que ele logou algumas mensagens de erro, mas não tem problema, eu vou fechar, e agora eu vou até o Docker Desktop novamente, e aqui nós podemos navegar até Files, na aba Files, nós podemos navegar até opt-kickloadbin, que é o diretório onde está o arquivo kc, e é o diretório onde foi salvado o nosso arquivo fc3-codeflix.

**[08:01]** Eu vou clicar com o botão direito, vou dar um save, vou navegar até a pasta, o diretório do nosso projeto, vou até .docker-kickload, e vou salvar aqui, dando um override nesse arquivo que já existia. Eu fiz isso para o docker-compose da raiz do projeto, que é o docker-compose que nós utilizamos para os testes manuais, para o nosso ambiente sandbox, porém, eu gostaria de fazer isso também para os testes end-to-end. Bom, então eu vou navegar até testes, end-to-end testes, e .docker-kickload, dar um salvar, vou substituir o arquivo, e é isso pessoal. Recomendo que vocês testem aí, mas não tem nenhum motivo para que os testes não passem, uma vez que as nossas alterações não influenciam em como os testes são executados, tá bom?

**[08:50]** Então é isso pessoal, espero que vocês tenham gostado. Na próxima aula nós vamos dar uma olhada nas outras telas, para verificar se existe algum outro problema de integração, e nós iremos fazer as correções que porventura sejam necessárias. Eu espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Ajustando o Client no Keycloak](../m25-integracao-com-frontend/f336-m25-a03-ajustando-o-client-no-keycloak.md) · [Ajustando output dos endpoints de Videos e Generos](../m25-integracao-com-frontend/f336-m25-a05-ajustando-output-dos-endpoints-de-videos-e-generos.md) →
