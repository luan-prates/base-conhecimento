---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 22
titulo: "Primeiro teste humano no projeto - falhou"
duracao: "13:21"
status: transcrita
conteudo_id: 17897
video_id: "d00088dd-c298-411e-b420-4b3a81d92987"
temas: []
---

# Primeiro teste humano no projeto - falhou

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Avaliando código implementado da fase 02](../m08-projeto-pratico-workflow-base/fc08-m08-a21-avaliando-codigo-implementado-da-fase-02.md) · [Planejamento das correções na fase 02](../m08-projeto-pratico-workflow-base/fc08-m08-a23-planejamento-das-correcoes-na-fase-02.md) →

## Resumo da plataforma

### Validação humana após a implementação
Um workflow de implementação com IA não termina quando os testes automatizados passam. A validação humana precisa subir o ambiente real, verificar banco, containers, logs e executar chamadas HTTP contra a aplicação em execução. Esse passo existe porque parte dos defeitos só aparece na integração completa entre build, runtime e infraestrutura local. Quando o sistema falha no primeiro endpoint mesmo com mais de 100 testes passando, o problema não está apenas no código de negócio, mas no recorte do que foi efetivamente validado.

### Teste manual com arquivo `.http`
Retomando o uso de ferramentas de apoio ao workflow, um arquivo `api.http` no REST Client transforma o teste manual em artefato versionável do projeto. Ele permite organizar endpoints, definir `baseUrl`, parametrizar credenciais e capturar valores de respostas HTTP para reutilização em chamadas seguintes, como `access token` e `refresh token`. Isso reduz atrito operacional e aproxima o teste manual de um script reproduzível. Quando a IA gera esse arquivo, ela também ganha um meio concreto para executar ou orientar validações pós-implementação.

### Captura e reuso de tokens nas requisições
Tokens retornados por login não devem ser copiados manualmente quando a ferramenta suporta extração de valores da resposta. Ao armazenar `access token` e `refresh token` em variáveis, o fluxo de teste fica contínuo e menos sujeito a erro humano. A limitação aparece nos tokens opacos enviados por e-mail, porque eles dependem de outro canal de entrega e não surgem diretamente na resposta do endpoint. Esse detalhe mostra que nem todo dado de autenticação pode ser automatizado da mesma forma dentro do arquivo `.http`.

### Diferença entre `src` e `dist` no runtime
O código em `src` é a fonte de desenvolvimento; o processo de execução da aplicação compilada depende do conteúdo gerado em `dist`. Quando a aplicação precisa de arquivos não TypeScript, como templates de e-mail em Handlebars, esses assets também precisam existir em `dist`, porque o runtime não lê automaticamente a árvore original de `src`. Se o comando `start:dev` recompila apenas código e ignora arquivos estáticos, a aplicação sobe, registra rotas e ainda assim quebra ao acessar uma funcionalidade que depende desses assets. O defeito só aparece no momento em que o serviço tenta carregar o template ausente.

### Falha silenciosa fora do alcance dos testes atuais
Retomando os testes de integração já existentes, eles validavam envio de e-mail em um contexto que não reproduziu a ausência do template compilado em `dist`. Isso acontece quando o ambiente de teste executa TypeScript diretamente ou usa uma configuração diferente da execução real da aplicação. O resultado é um falso senso de cobertura: a regra de negócio parece correta, mas o empacotamento dos assets não foi validado. Cobertura alta não garante que o artefato executável esteja completo.

### Erro de asset estático como categoria de defeito
O erro encontrado não é um bug tradicional de lógica, e sim uma falha de build/runtime relacionada a arquivos auxiliares. Templates, imagens, schemas, prompts, seeds e outros assets não compilados precisam entrar explicitamente no processo de cópia e, em muitos casos, no modo watch. Se isso não for tratado, a aplicação pode funcionar parcialmente e falhar apenas em caminhos específicos, como envio de e-mail de confirmação. Essa categoria de defeito exige checklist próprio, porque dificilmente será resolvida apenas ajustando tipos ou corrigindo código TypeScript.

### Feedback contínuo para evoluir o workflow com IA
Quando a IA deixa escapar um detalhe operacional recorrente, o ajuste correto não é só corrigir o arquivo atual, mas incorporar a lição ao processo. Isso pode virar regra em `CLAUDE.md`, instrução nas `rules`, etapa pós-implementação ou teste automatizado que valide a presença de assets necessários em `dist`. O objetivo do feedback contínuo é reduzir reincidência, não apenas apagar o incêndio da execução atual. Um workflow maduro transforma falhas reais em guardrails permanentes.

### Correção localizada versus investigação sistêmica
Encontrar a causa imediata do erro não encerra a análise. Se faltou copiar templates de e-mail, é razoável verificar se há outros arquivos não JavaScript ou não TypeScript sujeitos ao mesmo problema. Essa investigação evita correções estreitas que resolvem um caso e deixam a mesma classe de falha ativa em outro ponto do sistema. Em projetos conduzidos com IA, esse passo é especialmente importante porque o modelo tende a corrigir o sintoma mais visível antes de mapear o padrão estrutural do defeito.

## Transcrição

**[00:00]** Nesta aula nós vamos levantar o projeto e ver de fato se ele está funcionando. Então nós vamos criar usuário, gerar token JWT, nós vamos testar os endpoints do projeto. Eu vou criar uma nova sessão e não precisamos de um modelo como o Opus, o Sonnet aqui de 200k de tokens ou de 1 milhão. já é mais que suficiente. Eu vou usar o de 1 milhão para que a gente tenha um pouco mais de liberdade para poder fazer as coisas. Inclusive, eu quero verificar se ele está no médio. Também isso vai acelerar aqui, porque na hora que a gente colocar inicio ambiente, coisas desse tipo, vai bem mais rápido. Então, a primeira coisa que eu vou pedir para ele é verifique se o banco de dados... tem as tabelas.

**[00:58]** Só para que a gente possa entender como que foi esse processo todo, se ele limpou as tabelas do banco de dados, obviamente ele vai fazer o uso aqui do MCP do Postgres e vai demonstrar as tabelas. As tabelas têm dados, então se ele já está aqui com todas as tabelas, excelente. Deixa ele verificar se tem ou se não tem. Todas as tabelas estão vazias, então já estamos com o ambiente Ok, então quero que ele levante o ambiente e rode o NestJS. Eu até acredito que o container está de pé. Enquanto ele está fazendo aqui, nós podemos fazer um docker, compor os PS. Na verdade, dentro da pasta, os containers já estavam de pé.

**[01:55]** Mas deixa ele subir aqui novamente. Inclusive, todos estavam de pé. Temos o banco de dados, o meu pitch e o NERJES, mas o NERJES obviamente não estava rodando. Então ele vai ver se nós temos logs e vai levantar o serviço na porta 3000. Nós temos a resposta que ele conseguiu subir o servidor, nós temos aqueles 10 erros ainda de compilação, mas ele disse que o servidor está rodando em modo watch, os três serviços estão de pé. E nós temos as rotas registradas. Eu vou pedir para ele apenas mostrem os logs do StartDev que você rodou.

**[02:43]** Só para que a gente possa ver de fato que ele está com aquelas mensagens do NestJS, para a gente ter certeza que está tudo ok. Aquela... São Tomé, a gente tem que de fato verificar se tudo está ok. Então, o servidor não está rodando? Me mostre os logs. Eu não quero ver esse resumo que ele está demonstrando aqui, eu quero ver de fato os logs. Então ele fez até um teste, ele fez aqui uma chamada para a porta 3000, então o servidor está operando.

**[03:40]** Então ele mostrou ali a última linha do log, ele está um pouco desobediente. Ótimo, como que nós podemos fazer um teste disso aqui? Podemos usar várias ferramentas como o Insomnia, como o Postman, mas eu gosto de, quando estou trabalhando com o VS Code, de usar uma extensão chamada de REST Client, uma extensão bem famosa que a gente cria um arquivo .http, acho que inclusive eu não tenho nenhum arquivo aqui dentro do projeto. E fica fácil para que você faça as chamadas, faça as modificações, ele cria todos os HTTPs em modo puro. Isso vai para dentro do projeto também. Então eu vou pedir para ele criar um API .http com todos os endpoints de forma lógica para que possamos testar o projeto.

**[04:44]** pois se tiver qualquer ajuste que tenha que ser feito, ele pode fazer. Até não expliquei para ele sobre esse REST Client, mas eu acredito que ele vá entender porque isso já está no treinamento desses modelos mais conhecidos. Aqui está o API .http, então nós podemos trabalhar com variáveis para poder reusar valores, como fazer uma chamada para ver se a API está no ar. para fazer a criação do usuário, ele está usando base URL, e aqui nós podemos colocar o valor do e -mail do usuário e da senha que nós queremos criar. Eu só vou falar para ele que esse access token ou refresh token pode ser capturado das chamadas, então faça uma melhoria no API HTTP como access token e refresh token.

**[05:45]** podem ser reusados, capturados de response HTTP. Isso já vai ser suficiente, porque ele está pedindo para que a gente possa preencher esses valores, o que não tem nenhum problema, mas quando a gente fizer aqui um login, como esse, vai retornar os dois tokens, e a gente pode pedir para ele já armazenar. os valores direto nas variáveis, que aí nós podemos continuar fazendo as outras coisas. Então, deixa ele fazendo aqui as duas mudanças, ou até mais mudanças, conforme ele achou necessário. Então, agora, ele está colocando aqui esse login, apesar que ele está colocando isso em cima, poderia estar colocando mais embaixo, porque normalmente a gente declara a variável embaixo. Se tiver problema, a gente move. Não tem problema. A parte dos tokens opacos também, que tem esses outros dois aqui, nós teríamos que ficar fazendo a colinha, então não vai facilitar na hora de fazer os testes.

**[07:11]** Inclusive ele tem razão, porque eu estou querendo colocar isso aqui de forma automática, mas esses valores são enviados por e -mail. Ok, então o primeiro passo que eu vou fazer... É uma chamada direta, ele retorna o Hello World, isso já estava no scaffolding do NestJS, mas agora vamos criar um novo usuário. Então, eu tenho que passar e -mail e senha, que já estão definidos aqui. Vamos fazer a chamada. Ó, deu um erro, 500. Então, vamos perguntar aqui para ele. Fiz a chamada do Alf Redster, mas retornou... um erro 500.

**[07:59]** Verifique os logs. Vamos ver o que aconteceu. E veja, se eu não me engano, nós temos mais de 100 testes no projeto, mas mesmo assim nós não estamos conseguindo fazer o primeiro endpoint. Então toda essa implementação ainda está com algum problema. O erro é claro, o template de handlebars não existe em distmail templates confirmation ponto handlebars, que é a extensão dele aqui, no modo dev -start, não copia os arquivos estáticos para dist. Então, na verdade, eu não quero fazer essa mudança aqui agora. Eu quero deixar ele até já propôs o que precisa ser feito. Vamos entender qual é o problema.

**[08:48]** Deixar bem claro que nós temos o código fonte na pasta source, mas isso aqui não é executado em produção. Tudo que está aqui é compilado para JavaScript. O comando que executa o projeto vai rodar na pasta dist. Então, ele teria que copiar esses templates, ele tem que fazer o modo watch também para os templates de e -mail. Então, veja que eu não tenho aqui a pasta. Então, ele está falando aqui que deu justamente o erro, ele até não mostrou detalhes desse erro, mas provavelmente ele deve ter dado o erro aqui no serviço de e -mail na hora que ele foi carregar o template, que eu acho que é aqui que é carregado. Vai dar um erro lá que ele não conseguiu ler, que o template não existe, enfim.

**[09:34]** Então, olha que interessante. Testando o nosso projeto, inclusive tem testes de integração em que nós fazemos o envio do e -mail e depois ainda capturamos para ver se isso foi ok. Se tivesse qualquer erro, esse teste não passaria. Mas a questão é que quando eu rodo os testes, eu estou rodando... como o TypeScript. Teria como ele forçar para compilar tudo e rodar via JavaScript? Existem várias abordagens, mas é um erro totalmente silencioso. Vários testes não conseguiram capturar.

**[10:19]** Somente na hora que a gente fosse rodar o projeto de fato e fazer a verificação, é que nós iríamos ver isso. Então, por isso que é importante que a gente faça as revisões. faça os testes manuais ou ainda crie processos, a gente poderia criar uma outra etapa pós -implementação, até pedir para a IA fazer os testes de forma automática, Aqui com um arquivo desse, eu conseguiria fazer, Ela poderia acessar MCP de alguma outra ferramenta também, Para poder fazer essas chamadas, ou sem nada, Ela poderia inferir os endpoints e fazer essas Chamadas e aí gerar os erros e fazermos... As correções. Então, Isso aqui eu acho muito interessante porque demonstra Que mesmo com uma gama enorme de testes, Com devido cuidado, com planejamento, Eu poderia ter feito um planejamento muito bom em termos de fazer a revisão, Deixar tintim por tintim. Mesmo assim, Um detalhezinho de fazer a modificação num arquivo como esse, Que a modificação é só colocar aqui um...

**[11:29]** Um watch apontando lá para a pasta, faltou. Então, a IA não foi capaz de pegar isso, mesmo ela sendo bem treinada, Inclusive com o NestJS. Então, esses cenários, Eles são comuns. Esses ajustes, eles devem acontecer. O ponto é que eles precisam estar bem encaixados Para que eles funcionem de uma forma orgânica. A questão é justamente que no momento que eu encontro esses erros, Ele já vai tentar... fazer essa correção, Mas talvez não somente essa correção seja suficiente. Poderíamos avaliar mais o cenário, Perguntar se não tem outras coisas correlacionadas Que nós teríamos que fazer também. Então, não Deixe essas pontas soltas de trabalhar de forma desestruturada.

**[12:19]** Se eu quisesse apenas corrigir aqueles erros de TypeScript, Que é algo muito simples, ok, ele vai apenas sair colocando types, Uma vez que você já entendeu o que é necessário. Agora, Esse caso aqui, nós poderíamos talvez criar alguns testes, Fazer algumas outras coisas, Ou até mudar CloudMD ou rules para explicar para Ele quando tiver ativos que não são JavaScript ou TypeScript, Ele precisa considerar que isso precisa ser copiado ali, como está declarado. Dessa forma para que isso não aconteça, Aquele processo que nós falamos de um feedback contínuo. Então, Por aqui nós já temos uma lição muito valiosa Do que aconteceu em todo esse processo.

**[13:07]** Mesmo trabalhando de forma muito estruturada, Ainda temos alguns problemas. Então, na próxima aula, Nós vamos corrigir esses problemas, permitindo que nós consigamos, De fato, testar esses endpoints para valer.

---

← [Avaliando código implementado da fase 02](../m08-projeto-pratico-workflow-base/fc08-m08-a21-avaliando-codigo-implementado-da-fase-02.md) · [Planejamento das correções na fase 02](../m08-projeto-pratico-workflow-base/fc08-m08-a23-planejamento-das-correcoes-na-fase-02.md) →
