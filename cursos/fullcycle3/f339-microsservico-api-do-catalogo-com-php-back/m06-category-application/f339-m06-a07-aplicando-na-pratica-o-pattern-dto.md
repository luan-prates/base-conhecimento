---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Category Application"
aula: 7
titulo: "Aplicando na prática o pattern dto"
duracao: "09:38"
status: transcrita
conteudo_id: 10882
video_id: "d8af4a81-1b0d-49f4-8e38-feb5b74c5099"
temas: []
---

# Aplicando na prática o pattern dto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Category Application](f339-m06-category-application.md)

← [Desabilitar o php intelephense nos testes do vscode](../m06-category-application/f339-m06-a06-desabilitar-o-php-intelephense-nos-testes-do.md) · [Criar mock da entidade de categoria](../m06-category-application/f339-m06-a08-criar-mock-da-entidade-de-categoria.md) →

## Transcrição

**[00:00]** então agora a gente vai aplicar na prática o nosso PartnerDTO e por que que ele é importante? pensa aqui, vamos olhar nosso use case hoje, neste método aqui, no execute estou recebendo um único parâmetro, beleza, está tranquilo mas, pensa num caso onde a gente vai cadastrar e num cadastro eu posso receber, por exemplo, N parâmetros então eu poderia receber aqui num cadastro um name, um string e-mail e etc, então pensa que este método aqui vai ser num linguição de vários parâmetros, o que não é interessante então o que que a gente pode fazer e é super recomendado justamente para este Partner utilizar um DTO então aqui dentro de Application eu vou criar aqui um novo diretório, New Folder chamado DTO então todos os DTOs vão ficar aqui dentro então eu vou criar um novo DTO então eu vou ter um DTO pra entrada, vou ter um DTO pra saída então como vou ter de entrada vou ter de input até agora, DTO e isso vai ser o nome como que este Partner funciona primariamente define o namespace namespace namespace é core domain no caso é application DTO e lá, é uma classe normal e eu defino aqui no constructor dele utilizando o construct só pra ficar mais fácil de declarar esses atributos essas propriedades dessa classe tem que ser público

**[01:40]** então são propriedades públicas onde eu digo o tipo então string, no caso temos o id então basicamente é isso vamos definir nossas propriedades aqui um recurso já do php8 é utilizar read-on pra não alterar esses valores no caso aqui um ponto que é interessante ressaltar no docker file eu acertei pra versão 8.1 se eu tivesse utilizado a versão 8.2 eu podia acertar a classe inteira como read-on isso aqui funcionaria aqui não estou dando erro embora se eu rodar vai dar erro porque o meu interpretador do vscode está acertado pra versão 8.2 mas se você tiver utilizado a versão 8.2 pode utilizar lá no docker file só porque eu não vou fazer o build de novo aí vai funcionar o read-on que já acerta automaticamente pra todas as propriedades basicamente esse é o pattern a gente tem aqui um pra entrada e um pra saída vou ter aqui um output até agora gto beleza aqui eu defino também deixa eu copiar daqui e qual vai ser a saída na saída eu vou retornar o id eu vou retornar da categoria title pra ver aqui a nossa entidade só pra ver o que eu vou retornar dela chegou lá eu vou retornar o id o name, a description name a description o isActive isActive

**[03:20]** no caso esse aqui é um boolean aí esse aqui eu já posso deixar um valor de true de novo porque não é obrigatório o isActive pode ser um valor de true beleza e o createAt vamos ter um string com um createAt perfeito, vamos retornar aqui na saída no output o id, o nome a data descrição, a descrição se eventualmente tiver e o isActive então com isso a gente teve nossos DTOs agora o que eu posso fazer vou fechar aqui um pouco, vem aqui no nosso teste eu posso falar que aqui eu não vou receber mais um parâmetro jogado mas esse parâmetro vai ser um DTO então deixa eu criar aqui um input DTO que vai ser o nosso new input até agora esse mesmo input categoria DTO agora vamos para completar mais então input categoria DTO, onde eu vou passar um id, veja que o teste inclusive nesse caso aqui eu estou testando o DTO fixando ele

**[05:00]** vou passar aqui um id fixo por enquanto tendo um string e aqui eu forço que tem que ser um DTO se eu rodar esse teste que vai falhar porque hoje está recebendo string e agora eu falei que tem que ser um input categoria DTO com o nome de input com o nome de posso definir o nome input recebe input DTO perfeito pronto já defini como vai ser o DTO de entrada e eu posso ver que a saída desse cara tem que ser uma instância de output output categoria DTO deixa eu importar esses DTOs aqui no nosso teste importo esses dois caras eu importo o input e eu importo também o output perfeito, então eu já defini que a entrada é um DTO e a saída tem que ser um DTO se eu rodar obviamente vai dar erro porque não está retornando um DTO ainda aqui eu posso inclusive usar o nosso output deixa assim output

**[06:40]** categoria DTO perfeito e para dar certo aqui eu retorno um new output categoria DTO e nesse DTO agora eu sou obrigado a passar todos os parâmetros já vamos fazer o correto aqui já vamos finalizar esse nosso use case agora eu quero pegar nossa categoria já que esse cara retorna para mim uma categoria retorna um agregado categoria é a nossa entity vou chamar de categoria entity ou simplesmente entity eu já sei que categoria é a nossa entity então eu faço thisDepositor no nosso método find1 para lá eu passo o id o id a gente tem aqui no nosso input id perfeito, depois a gente só tem que espiar para verificar se realmente eu mou os métodos corretos ele me retorna na categoria eu vou simplesmente converter essa categoria neste cara daqui então esse é o passo que é o id eu pego da categoria id o que mais ele precisa o name aí eu pego da categoria name ele precisa o que mais?

**[08:06]** da description, aí eu passo aqui categoria description o que mais ele precisa? isActive aí eu pego nossa categoria isActive e por último eu preciso passar aqui o createAt e no createAt eu retorno a nossa categoria com o nosso método createAt que retorna justamente a string já formatadinha do jeito que eu preciso perfeito, o nosso use case está pronto nosso teste está pronto e vamos ver a hora da verdade vamos dar rodando o teste agora olha só, teve um erro, é importante entender o erro porque o erro ah tá ele não encontrou essa categoria id porque que não encontrou?

**[09:00]** como a gente mockou a nossa, ou seja eu mockei o repositório eu não falei que ele tem que retornar pra mim eu simplesmente falei, aqui eu passo aqui endReturn e nesse endReturn eu poderia passar aqui um new até agora e criar uma nova categoria pra retornar pra mim isso é que daria certo, mas eu fazendo esse new até agora, eu estou testando também a nossa categoria então o que eu posso fazer? não só posso, mas devo fazer pra não testar a categoria, eu posso mockar ela também, é uma alternativa é exatamente isso que a gente vai fazer na nossa próxima aula que é um mock de categoria então é isso aí, e bora pra nossa próxima aula

---

← [Desabilitar o php intelephense nos testes do vscode](../m06-category-application/f339-m06-a06-desabilitar-o-php-intelephense-nos-testes-do.md) · [Criar mock da entidade de categoria](../m06-category-application/f339-m06-a08-criar-mock-da-entidade-de-categoria.md) →
