---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API e testes e2e nas categorias"
aula: 13
titulo: "Teste manual api de categorias"
duracao: "06:45"
status: transcrita
conteudo_id: 7865
video_id: "b896fa52-6291-4f3c-9172-1fd2d9d94245"
temas: []
---

# Teste manual api de categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API e testes e2e nas categorias](f338-m09-api-e-testes-e2e-nas-categorias.md)

← [Correções finais nos testes de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a12-correcoes-finais-nos-testes-de-categoria.md) · [Boas-vindas ao módulo de agregado de genre](../m10-agregado-de-genres/f338-m10-a01-boas-vindas-ao-modulo-de-agregado-de-genre.md) →

## Transcrição

**[00:00]** Chega agora de fazer TDD, chega de fazer testes automatizados, agora a gente vai fazer um teste manual onde efetivamente nós vamos abrir a nossa API e testar o comportamento dela, testar cada endpoint que ela tem ali ver como que realmente ela está funcionando, ver se realmente a gente fez toda a cobertura de testes e pegou todos os eventuais bugs, eu espero que sim. Agora a gente vai ver na prática, ver se realmente as coisas estão funcionando como deveriam. Então, bora lá. Aqui, eu vou utilizar o Postman, você pode utilizar alguma extensão do Versicode, você pode utilizar o Insoni, enfim. O que a gente faz? Eu vou clicar aqui no Postman, vou criar um New Workspace, para esse projeto aqui em específico, para a gente ter separadinho. Vou chamar esses caras aqui de Microservices, Admin, Catálogo, Vídeo.

**[00:47]** Vou deixá-lo como Público, para vocês terem acesso depois. Ok, tem o meu novo Workspace aqui, depois eu posso criar as Collections para ter separadinho todos os nossos testes aqui. Vamos criar uma nova Request. A URL do nosso projeto é localhost, o Docker vai expor na porta 8000, e eu vou bater no nosso endpoint API para ver se nossa API está respondendo. Está respondendo, perfeito. Vou criar uma nova Request, agora, para as categorias, para eu instalar elas. Ponto importante, se eu simplesmente fizer assim, vai estar fazendo como se fosse, por exemplo, um teste de HTTP, ou se fosse uma aplicação Web normal, no caso aqui é um API. Para isso, é interessante, enfim, ir aqui nos Readers dessa Request e mudar, mudar esse Accept aqui, por exemplo, para Application.json, especificar que é uma Request Application.json.

**[01:41]** Accept, e aqui eu passo para Application.json. Posso passar aqui um Content-Type também, interessante, a gente fazer assim, e também passa um Application.json, só o Accept ali já daria certo. Não vai mudar nada, no caso aqui eu já estou listando as categorias, então veja que trouxe aqui para mim certinho. Esses Readers aqui são interessantes, importantes para a gente fazer nossas validações depois, testar as validações. Então veja, quando não tem nenhum dado, está aqui. O que eu vou fazer então? Vou duplicar isso daqui, clique duas vezes em cima, vou persistir algo no banco. Então agora a nossa Request é do tipo Post, para esse endpoint aqui mesmo, e no query aqui eu não vou passar nada por enquanto, para verificar se está validando, está validando, perfeito. Agora que eu vim em Buddy, marca essa opção Raw, a gente vai passar aqui um JSON, e para o Name.

**[02:36]** Eu vou passar aqui um novo Name, vou misturar por três línguas para fazer, New Name, e para Description, vou passar em New Desk. E aqui eu não vou nem passar, você pode testar aqui também as opções, persistiu, retornou ela aqui, status code 201, perfeito, volta aqui a nossa listagem, aqui a nossa categoria, maravilha, exatamente como tem que ser. Ok? Então testei a listagem, testei a inserção, vou inserir mais uma, vou inserir mais algumas na verdade. Como o nome aqui não é único, então posso inserir a mesma categoria aqui sem problema, só para a gente ter algumas informações.

**[03:21]** Vamos testar aqui a paginação, vou persistir mais algumas, para a gente ter mais de 15 para paginar. Ok, está aqui, as categorias certinhas, posso aumentar aqui, o total está 17, página atual 1, last page 2, first page 1, total por página, perfeito. Page 2, estou passando aqui, lembrando que eu pedi também bem para antes, passo page 2, dá na mesma, custa apenas 2 resultados, perfeito, total está 7, estou na página 2, está 7, está lindo.

**[04:07]** Então agora vamos testar aqui, nosso edit, agora é uma request do tipo push, eu preciso passar o ID da categoria que eu quero editar, quero editar essa aqui, essa última que eu cadastrei, eu passo aqui o ID da categoria, se eu passo um ID inválido, ele vai me dar um 404, hotpound, perfeito, passo um ID válido, e aqui no body, não preciso passar description, passo apenas um updated name, você pode passar dados inválidos aqui para verificar, por exemplo, vou passar membro vazio, então tem que dar um 422 agora, perfeito, vamos atualizar o nome, me retornou que o nome é atualizado, se eu volto aqui na nossa listagem, na página 2, que é esse aqui que a gente está vendo, é este final A92, então, se eu voltar aqui na página 1, vou fazer ele aqui, final A92, fica mais fácil só ele, a gente já testa o notifowl também, então o que eu vou fazer, nessa request get aqui, vou vir aqui e listar só este que a gente acabou de atualizar, para ver se a aplicação realmente atualizou, notifowl, passamos o id da categoria, mem updated, perfeito, então o nosso show também está ok, com listagem, o show,

**[05:47]** post, edição, e passamos agora o nosso delete, vou clicar aqui esse edit, o que vai fazer agora é delete, passo o id da categoria que eu vou deletar, não precisa passar nenhum body, vou passar um id inválido, vamos dar um 404, 404, notifowl, agora notifowl, passo agora a categoria que existe, no content, e deletou, tanto é que se eu volto aqui a nossa listagem de todas, agora o meu total aqui, passou a ser 16, está perfeito, assim tem que ser, então veja que as nossas categorias aqui, são exatamente como a gente precisa, com todos os dados que a nossa API, o nosso frontend, precisa para consumir, então é exatamente como tem que ser, está tudo ok, é isso ai, e bora para o nosso próximo modo.

---

← [Correções finais nos testes de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a12-correcoes-finais-nos-testes-de-categoria.md) · [Boas-vindas ao módulo de agregado de genre](../m10-agregado-de-genres/f338-m10-a01-boas-vindas-ao-modulo-de-agregado-de-genre.md) →
