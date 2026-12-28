---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Projeto: Arquitetando um app multi-tenant"
aula: 17
titulo: "Testes de Controllers"
duracao: "05:12"
status: transcrita
conteudo_id: 17625
video_id: "c80f89bd-8607-4dec-8c57-313e602c019e"
temas: []
---

# Testes de Controllers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Projeto: Arquitetando um app multi-tenant](f416-m09-projeto-arquitetando-um-app-multi-tenant.md)

← [Testes de Usecases](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a16-testes-de-usecases.md) · [Testes de Consumers](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a18-testes-de-consumers.md) →

## Transcrição

**[00:00]** Olá, pessoal, tudo bem com vocês? Seguindo aqui o nosso planejamento de testes. No Domain ainda eu tenho alguns testes aqui, por exemplo, do Enums, para garantir se o meu validator está tudo certinho. No Model, se você tivesse alguma conversão de um to, o Model A to B, Você também poderia validar aqui que quando você converte de escolinha para escola, por exemplo, o campo A vai para o campo B, o campo C vai para o campo D e deveria funcionar corretamente. Também você poderia colocar aqui. Mas nessa aula, vamos pular aqui para a camada de controladores e vamos dar uma olhada. Observe bem aqui. Em controladores, eu subo um BaseTest, porque ele vai subir o servidor. Eu preciso das configurações. Então, no caso aqui, eu não subo nenhuma instância. Eu subo uma configuração de teste, uma básica de teste. Então, por isso, BaseTest. Subo o meu validador aqui, registro o meu validador. Eu preciso fazer isso, porque ele é registrado no main, para quando a gente for rodar os testes e eu mandar algum valor errado no status, ele garanta e começa a executar meus testes. Então, só temos um controller.

**[01:04]** Agora, pessoal, é hora de mudar a chave mental de novo. Ou seja, eu testei infra conectando com o banco, agora eu estou testando o caso de uso, então eu vou validar caso de uso, cenário, mas, max, min, toda aquela parte ali de borda. Agora eu vou testar só request e response. Basicamente isso aí, tá bom? Então, mais uma vez, eu testo ali o método construtor do meu controller, tá tudo certinho, tá? E aí eu vou testar cada endpoint do meu controlador. Vou botar ele aqui lado a lado para você ver. Por exemplo, aqui. Vou pegar aqui o primeiro, getAllTasks, olha o mock de novo funcionando aqui, eu vou criar um controlador de mock, vou instanciar aqui o mock do caso de uso, que eu vou utilizar neste carinha, vou dizer ali que o path é apv1-tasks, vou começar a fazer aqui cenários, daqui ele vai para o servidor de parâmetros, de retorno, e começa. Devo retornar o internal CVE status code quando o use case retornar um erro qualquer.

**[02:02]** Então, eu espero que o useCase retorne o mock erro em useCase, chamo o mock ali dizendo do useCase aqui, a gente está nesse if aqui. E garanto que chegam 500, está aqui 500, e o resultado do body foi um erro, vai me retornar ali o erro que a gente esperava. E aqui embaixo, eu tenho aqui o teste do OK, ou seja, sem esse if aqui, eu posso passar direto aqui para o 200, ou seja, eu devo retornar OK status query e as tarefas. Então, eu morco aqui as tarefas que podem vir, eu digo que é isso que me retornou no meu caso de uso, está vendo? Expected essas tarefas, não retornou nenhum if, foi chamado uma vez só, o método aqui do Colibri para fazer teste de requisição, eu digo ali qual método HTTP, eu digo o path, a URL, o path é como se eu estivesse registrando no servidor e a URL é o que eu estou chamando, tá?

**[02:53]** e eu digo ali qual é o endpoint que eu estou chamando aqui do meu controlador. Então, aqui é a validação, não deve retornar nenhum erro, eu devo retornar o status code tal, result não deve vir vazio e result que veio ali deve ser igual a este aqui, tá bom? Vou postar aqui um create, pessoal, para vocês verem o próximo aqui. segue a mesma linha. Então, eu vou testar aqui o decode body. Devo retornar bad request quando ocorre um erro no decode body. Por exemplo, o body veio vazio. Devo retornar o interview server quando acontecer de retornar um erro geral. Eu não tenho nenhum erro tratado. E devo retornar um 201 quando… E a resposta do creator de data, que é o que está esperando aqui embaixo, está vendo? Uso ali o testrequest do Colibri, onde eu digo o método, o PFL, o RL, o body também, que foi enviado lá na aquisição, e o endpoint, que nós estamos chamando. Eu vou mostrar aqui o UpdateTask, que é legal, que ele tem ali mais uma validação, por exemplo, aqui. BadRequest, quando for retornar um GET aí de par, ou seja, esse carinha aqui, esse if, devo retornar um BadRequest. Se me retornar um erro no momento de decodeBody aqui, eu devo retornar também um BadRequest.

**[04:01]** E esse daqui, que é o cenário Waste, é de um regra de negócio. Devo retornar o Bad Request quando eu receber um erro do Use Case, que é a task que não existe. Então, mopo o cenário, digo o erro que eu espero e faço a chamada ali, usando o RequestTest. Também testa ali o erro de cá, ou seja, se o erro foi um erro que eu não esperava, um erro general, e o final finaliza ali com o empty response usando o quadro. Eu vou retornar no content quando a task for atualizada corretamente. Então, é um punch com o path tal, o url tal, o body tal e o... 8-point lá do meu controlador e eu só testo o status code, já que não tem body para eu testar. Tá vendo, pessoal, como é bacana também e fácil de gerar um teste ali de controlador, ele vai passar em todo o controlador aqui e vai testar uma ou outra, tá vendo? Vou pegar aqui os exemplos, delete test que segue a mesma linha. Se eu pegar um patch parando, se eu retornar um erro onde noctil existe e se eu retornar um erro geral também e também se eu conseguir excluir com sucesso, eu devo retornar um 124 com o body vazio.

**[05:06]** Tá bom, gente? Olha que bacana. Mais um teste finalizado ali. Te vejo na próxima aula.

---

← [Testes de Usecases](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a16-testes-de-usecases.md) · [Testes de Consumers](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a18-testes-de-consumers.md) →
