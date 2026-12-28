---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura em camadas e MVC"
modulo: "Camada de Apresentação"
aula: 5
titulo: "Tratando Exceções com Elegância Centralizando Erros no Controller"
duracao: "04:21"
status: transcrita
conteudo_id: 16018
video_id: "bd1cc277-dfc4-45e5-860c-4f08c206069e"
temas: []
---

# Tratando Exceções com Elegância Centralizando Erros no Controller

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura em camadas e MVC](../f415-arquitetura-em-camadas-e-mvc.md) › [Camada de Apresentação](f415-m03-camada-de-apresentacao.md)

← [Feedbacks e Status Codes no Controller](../m03-camada-de-apresentacao/f415-m03-a04-feedbacks-e-status-codes-no-controller.md) · [Novas Operações na Apresentação Handlers Enxutos e Padronizados](../m03-camada-de-apresentacao/f415-m03-a06-novas-operacoes-na-apresentacao-handlers-enxutos.md) →

## Transcrição

**[00:00]** E aí pessoal, nas últimas aulas a gente configurou aqui alguns padrões de resposta, como resposta de sucesso e resposta de erro. Só que a gente fez de um jeito que basicamente a gente consegue ter o response success e o response error, né? E aí a gente vem aqui no nosso controller e coloca um catch. Só que não ficou ainda muito legal, então a gente consegue ainda melhorar e deixar o nosso controller ainda mais limpo e mais organizado. Como a gente pode fazer isso aqui juntos, tá? Então a gente vai vir aqui, a gente vai excluir todo esse catch, e a gente vai excluir também esse tried aqui de cima, e vai ficar dessa forma o nosso create. Vai ficar ainda mais limpo aqui o nosso código, tá? Então vai ficar bem organizadinho, porque a gente vai tratar a nossa exception em um outro lugar, o que faz ainda mais sentido a gente organizar dessa forma.

**[00:49]** E olha como fica simples aqui o nosso controller do jeito que a gente precisa. Validação de um lado e chamada e gestão de informação para outro lugar, chamando uma interface. Então a gente vai vir aqui nas nossas rotas, beleza? Então a gente vai vir lá no nosso routes e a gente vai mudar uma coisa aqui dentro. A gente vai receber também aqui o método next, beleza? E a gente vai mandar esse método next aqui para frente também, dentro do nosso create, beleza? E agora a gente vai vir aqui no nosso errors e a gente vai criar um novo arquivo aqui dentro, tá? Que a gente vai chamar de errorHandler.ts, beleza? E com esse error conhecer renda a gente vai começar a criar aqui juntos então a gente vai importar aqui request a gente vai importar response e next function do Express tá a gente tava importando sempre request-response a gente vai colocar next function agora junto a gente vai importar também o nosso app eu a gente tem aqui dentro da nossa mesma pasta do nosso app eu tá a gente vai importar também o nosso é pior que a gente criou lá atrás nós nas primeiras aulas aqui do controle a gente vai utilizar ele aqui também agora a gente vai colocar um export function vamos colocar erro handler beleza então eu rendo a gente vai colocar um rr do tipo erro beleza a gente vai colocar request do tipo request. Deixa eu só minimizar aqui. Vamos colocar response do tipo response.

**[02:06]** E next function do tipo next function. A gente vai verificar se o erro é uma instância de app error. Então se ele é do tipo app error. Quer dizer que a nossa aplicação retornou esse erro. Então a gente vai dar um return has.status. E a gente vai colocar o err.statusCode. Que a gente já tem esse padrão. A gente vai colocar o err.statusCode, né? Que a gente já tem esse padrão. A gente vai colocar .json aqui e vamos colocar aqui dentro de parênteses. E aqui a gente vai fazer a mesma coisa que a gente tinha feito. Vamos colocar a sucessoFalse e vamos colocar a nossa mensagem. Vai ser o message, vai ser err.message, beleza? Agora, se não for, a gente pode colocar um console.log aqui se a gente quiser esses erros no nosso log, tá? Ou então depois você pode configurar um log aqui, um padrão de log na sua aplicação, criar um padrão de log bem legal para poder jogar para um Kibana, para algum lugar, para um Deradog, para algum lugar de logs mesmo, tá?

**[02:57]** Mas aqui como a gente não tem, eu vou colocar um console.log mesmo. A gente vai colocar um erro inesperado ou um unexpected error, se você quiser. Vamos colocar um erro inesperado aqui, por exemplo. E a gente vai colocar err aqui no final. E a gente vai colocar um return has ponto status code, caso a gente não seja do tipo app error, né? Na verdade vai ser status e a gente vai colocar um 500 aqui caso a gente não conheça, ponto json e a gente vai colocar novamente, vamos colocar aqui dentro, sucesso, falso, beleza? E vamos colocar um message, erro interno do servidor, beleza? Caso a gente não conheça esse erro. E agora a gente vai voltar lá nas nossas rotas, e a gente vai colocar um router.use, tá? E a gente vai colocar aqui dentro o nosso error handler, beleza?

**[03:43]** E dessa forma a gente já vai estar utilizando o nosso erro handler beleza e dessa forma a gente vai estar utilizando o nosso handler e assim a gente basicamente tem o nosso controller de um jeito muito mais organizado agora ele simplesmente faz chamadas então ele faz a chamada para validar ele faz a chamada para fazer as coisas não serve isso é caso aconteceu algum erro simplesmente um ídolo que a gente acabou de criar de erro handler faz o gerenciamento para a gente, cuida de todo o erro aqui, de uma forma muito mais elegante, mais simples também para o nosso projeto, beleza? Então, é basicamente essa organização que a gente pode fazer aqui com o nosso construtor, validação, criação e assim por diante. Então, vejo vocês na próxima aula.

---

← [Feedbacks e Status Codes no Controller](../m03-camada-de-apresentacao/f415-m03-a04-feedbacks-e-status-codes-no-controller.md) · [Novas Operações na Apresentação Handlers Enxutos e Padronizados](../m03-camada-de-apresentacao/f415-m03-a06-novas-operacoes-na-apresentacao-handlers-enxutos.md) →
