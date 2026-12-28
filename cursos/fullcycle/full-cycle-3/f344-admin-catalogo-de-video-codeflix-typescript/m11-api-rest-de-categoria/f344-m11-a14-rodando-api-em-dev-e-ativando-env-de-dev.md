---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 14
titulo: "Rodando API em dev e ativando env de dev"
duracao: "05:06"
status: transcrita
conteudo_id: 11754
video_id: "830c79b8-5a8e-42e3-87a1-ed497aef132f"
temas: []
---

# Rodando API em dev e ativando env de dev

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Fechando testes de integração do controller de categoria](../m11-api-rest-de-categoria/f344-m11-a13-fechando-testes-de-integracao-do-controller-de.md) · [Criando interceptor para envolver os dados da API](../m11-api-rest-de-categoria/f344-m11-a15-criando-interceptor-para-envolver-os-dados-da-api.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuamos essa saga aqui no nosso CodeFix, só estou diminuindo o catálogo. Agora, depois de a gente construir esse teste de integração, mesmo ainda não tendo ali o teste end-to-end, a nossa API está pronta. A gente já chegou aqui às conclusões que todos os endpoints devem estar funcionando. Então, nessa aula, nós vamos brincar aqui brevemente com essa aplicação, rodando ela ali com o Nest, e ver se o contrato da API está, justamente, adequado ao front-end que é construído com o React. Então, vamos dar uma brincada aqui com a nossa API de categoria pela primeira vez. Estou utilizando uma extensão chamada de REST Client.

**[00:45]** Não sei se eu já mostrei ela aqui no curso, mas, inclusive, acho que só não coloquei ela no DevContainer. Acabei colocando... Não, não coloquei. Então, vou acabar colocando ela aqui como referência. Vou adicionar aqui... Apesar que eu sempre clico nisso aqui na esperança dele adicionar, ele não adiciona. Mas eu vou copiar aqui o ID da extensão e coloco também. Já fica aí como referência. Ele está pedindo aqui para eu fazer o build, eu vou fazer porque eu já tenho ela instalada aqui. Então, vamos abrir o configmod.

**[01:32]** E nós temos a leitura do env, que é baseada no nosso ambiente, mas quando a gente está rodando aqui esse dev, ele não vai ter um node env dev. Ele vai acabar lendo um env inexistente e vai tentar ler um env. Então, a gente poderia criar um env somente aqui. E eu poderia ter também um env de exemplo. Então, isso aqui seria um env para desenvolvimento. Então, aqui vem o env example. Pronto. Então, no nosso env que vai ser lido, ele vai pegar o SQLiteMemory, que já está bom aqui, matou o processo, ele vai limpar todos os dados.

**[02:22]** Então, vamos rodar o npm runstart dev e ver o que vai rolar aqui. Então, olha só. Temos a nossa API. Vamos pesquisar uma informação. E o nosso contrato da API aqui já está ok. Para a listagem, que era o que eu já tinha falado para vocês aqui no list. Toda vez agora que eu abrir... Na verdade, não é nesse list. Toda vez que eu abrir aqui o arquivo, o Priori vai querer que eu troque apóstrofe por aspas, ou ao contrário, não lembro.

**[03:09]** Vamos abrir aqui o list... Na verdade, o categoryPresenter. A gente já está colocando aquele Deira e o Meira, já está testado. Então, por isso que veio para cá. Mas vamos pegar aqui o caso quando a gente cadastra uma nova categoria. Então, enviei para cá receber essa categoria, mas a gente quer manter esse Deira também. Então, o Deira vai ficar no retorno quando uma categoria é criada, quando eu pegar uma categoria, quando eu atualizar uma categoria. Uma opção seria justamente que a gente chegasse no controller, não teria problema nenhum, categories.controller, e poderia configurar esse Deira aqui.

**[04:01]** Inclusive dá até para retornar um array, mas isso vai ser muito ruim, porque se a gente precisar depois mudar esse contrato, é bom que a gente delegue isso para outra camada. Já no caso aqui do Presenter, como sempre nós estamos trabalhando já com o contrato, então aqui está ok, porque eu vou ter esse Deira e esse Meira. Se eu quiser trocar, todo mundo que estiver envolvido ali vai acabar sendo trocado também automaticamente. Mas os outros caras que não são coleção, a gente precisa de uma maneira interessante para poder lidar com isso. Então, a gente vai aprender como fazer isso no NERSC também, para poder consolidar essa parte do contrato da API, que a gente consegue testar lá de forma mais produtiva no end-to-end, já testando com esse formato.

**[04:50]** Mas é bom que nessa aula que a gente já rodou a aplicação com o modo em memória, ativou aqui o env, então fica mais uma mudança aqui no nosso projeto. Então, pessoal, vamos seguir a nossa saga, é isso aí. Até a próxima.

---

← [Fechando testes de integração do controller de categoria](../m11-api-rest-de-categoria/f344-m11-a13-fechando-testes-de-integracao-do-controller-de.md) · [Criando interceptor para envolver os dados da API](../m11-api-rest-de-categoria/f344-m11-a15-criando-interceptor-para-envolver-os-dados-da-api.md) →
