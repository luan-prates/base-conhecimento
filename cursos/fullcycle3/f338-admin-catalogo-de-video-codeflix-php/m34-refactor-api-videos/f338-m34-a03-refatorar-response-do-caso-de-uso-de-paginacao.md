---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor api videos"
aula: 3
titulo: "Refatorar response do caso de uso de paginação"
duracao: "05:35"
status: transcrita
conteudo_id: 9317
video_id: "c088f848-ec27-4541-b85b-8b4ad65e8ffb"
temas: []
---

# Refatorar response do caso de uso de paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor api videos](f338-m34-refactor-api-videos.md)

← [Analisando os problemas da api de videos](../m34-refactor-api-videos/f338-m34-a02-analisando-os-problemas-da-api-de-videos.md) · [Criar um adaptador para a apis](../m34-refactor-api-videos/f338-m34-a04-criar-um-adaptador-para-a-apis.md) →

## Transcrição

**[00:00]** Agora que a gente já fez todo o nosso disclaimer de toda a teoria que precisa ser feito agora vamos na prática então começar o nosso processo de avaloração. Eu vou começar aqui pelo nosso use case. Primeira coisa, eu vou trabalhar no teste desse use case. Então eu vou abrir aqui o nosso ListViewsUseCase. Então eu vou abrir aqui o nosso UnitTest. Aqui no UnitTest, a gente molcou aqui o nosso DTO de entrada, tranquilo. Mas o que importa pra mim aqui é essa saída. A gente está esperando que ele retorne um objeto, uma instância, desse paginate ao tipo DTO. Só que eu vou até deletar esse cara daqui. Eu já comecei deletando ele pra dar bug no nosso projeto. Ou seja, ele vai quebrar o nosso teste e é assim que eu quero. Pronto, removi. Removi e já quebra uma porrada de coisa aqui pra gente.

**[00:47]** Começando pelo nosso teste, esse cara que não existe mais. Agora eu quero que o nosso use case retorne aquele paginate ou interface que é justamente aquele tipo repositório retorna. E essa nossa interface, ela está lá no domínio. Então eu posso utilizar no use case com sucesso. Então paginate ou interface. Então eu espero que seja algo do tipo paginate interface. Se eu roto isso aqui já vai falhar. Vou dar um ponto alt F. Esse aqui já está falhando. Tem que falhar mesmo. Eu só vou ver se eu importei essa interface, certinho? Importei ela. Falta deletar aqui o nosso DTO de saída. Esse aqui que eu não entendo mais. Ok. Controlo alt F de novo. Ainda tem erro de execução. Esse aqui. Danil, nosso use case.

**[01:43]** Aqui está dando um outro erro aqui, que é um erro de helpers functions. Na realidade é de um outro teste que eu fiz uma vez. Que é a próxima aula que a gente vai ter. Uma das próximas aulas. Aqui, no meu composer. Esse aqui. Ah tá. Porque ele não está mapeado com o que eu já tinha feito. Só para resolver isso, o que a gente pode fazer? Fabrica um terminal, um bash. Aqui, novo bash. No meu comando composer. Dump. Autoload. É isso. Vou terminar aqui. Feito. Agora só roda aqui o teste de novo. Rodar aqui o nosso teste unitário. Vai falhar.

**[02:28]** Controlo alt F. É, agora sim. Agora está dando um erro. Não um erro de compilação. Não um erro do código em si. Mas, agora está dando um erro. Porque não atendeu a nossa inserção. Controlo alt F de novo. Aí. Está falhando justamente porque não retornou o tipo que a gente definiu. Então, uma vez que a gente já faturou esse teste aqui. Agora, o que nós temos que fazer? Eu vou vim com o nosso use case e fazer ele atender o nosso teste. Então, aqui ele já está dando um erro. Porque a gente nem tem mais esse digital de saída. Eu deletei ele. Simplesmente deletei. Podia até deixar também. Acho que vou até deixar ele ali depois. Só para servir como registro órfão. Como algo que a gente utiliza um dia. Então, agora como espera o retorno. Deixa eu até pegar o nosso use case. Teste novo. O retorno seja paginate interface. Mais fácil aqui para a gente.

**[03:13]** Então, eu falo que o retorno disso é do tipo paginate interface. E que eu retorno isso. Vamos ver se até o nosso use case ficou mais simples. E aqui eu estou retornando algo que é do tipo paginate interface. Perfeito. É o que eu preciso. Vou rodar aqui o teste novo. Controlo alt F aqui. E passou. Então, aqui já está ok. Vou rodar todos os nossos testes. Acho que o nosso teste de integração. Ele vai falhar também. Se falhar a gente já pega ele agora. Então, vou voltar aqui para o nosso teste. Controlo alt L para rodar todos os testes. Veja que os testes de integração são bem rápidos. Olha, aqui já falhou uma porrada. Vamos só esperar ele ilustrar para a gente o que foram os erros. Agora a questão do nosso paginate.

**[03:59]** Presenter. Itens. Por que está dando erro agora? Agora até mesmo os nossos testes de end-to-end também falham. Por que? Porque aqui, no nosso controller. É que eu estou tirando o total. Itens. Agora eu tenho um método lá chamado itens. Fica até mais fácil completar aqui. E agora a gente tem uma implementação de uma interface retornando. Então, total. Aqui é o current page. Aqui é o last page. Aqui é o first page. First page. Tool. E aqui o font. Perfeito.

**[04:46]** Vamos rodar de novo. Vamos ver se vai diminuir a quantidade de erros. Já diminuiu alguns erros ali. Acho que o de integração ainda vai ter erro. Então, veja. O nosso de integração ainda tem erro. Aqui. Deixa eu copiar aqui. Vamos abrir o nosso teste de integração. E aqui também. Porque aqui a gente não tem mais essa propriedade itens. Agora a gente tem um método itens. Então, temos mais o total. Temos um método total. Ctrl Alt L de novo. E vamos ver se aqui vai passar agora. Acredito que agora finalmente a gente resolveu todos os erros. E o nosso primeiro passo no processo de refederação.

**[05:31]** Acho que está pronto. Feito isso, está pronto. Então, é isso aí. E bora para a nossa próxima aula.

---

← [Analisando os problemas da api de videos](../m34-refactor-api-videos/f338-m34-a02-analisando-os-problemas-da-api-de-videos.md) · [Criar um adaptador para a apis](../m34-refactor-api-videos/f338-m34-a04-criar-um-adaptador-para-a-apis.md) →
