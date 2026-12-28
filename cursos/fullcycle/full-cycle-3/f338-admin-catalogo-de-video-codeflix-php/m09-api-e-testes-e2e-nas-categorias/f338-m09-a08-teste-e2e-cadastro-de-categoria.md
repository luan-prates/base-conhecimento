---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API e testes e2e nas categorias"
aula: 8
titulo: "Teste e2e cadastro de categoria"
duracao: "10:36"
status: transcrita
conteudo_id: 7860
video_id: "440c97d0-0b4b-4993-8177-200c67ec6def"
temas: []
---

# Teste e2e cadastro de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API e testes e2e nas categorias](f338-m09-api-e-testes-e2e-nas-categorias.md)

← [Teste e2e validações de cadastro de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a07-teste-e2e-validacoes-de-cadastro-de-categoria.md) · [Teste e2e atualização de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a09-teste-e2e-atualizacao-de-categoria.md) →

## Transcrição

**[00:00]** Continuando, o que nós vamos fazer agora? A gente vai efetivamente testar um cadastro, onde eu vou passar dados reais, para verificar o que acontece. A gente pode testar alguns cenários, como por exemplo, a description opcional. Em um cenário eu posso passar apenas o name, no outro eu passo a description, e simplesmente a gente vê como que ela se comporta em todas essas opções. Vamos colocar aqui o nosso teste agora. Vou usar o ctrl-d para fechar a aba do lado. Vamos usar o request totalmente como a gente fez aqui. Porém aqui no payload eu vou passar o nome, vou passar o nome real, por exemplo, new category.

**[01:02]** Vou passar apenas o name neste caso aqui, depois a gente pode testar outras opções. E o que tem que ser o nosso retorno? A gente pode ver aqui um response, para ver o que a gente tem de dados para debugar. E o status code tem que ser de 201. 201. Passo no response. Assert status. Então nós temos o nosso response. Http created. Fez de 201, perfeito. Ctrl-alt-r. Tem um erro, vamos ver por que deste erro. Olha, a gente teve um erro de 500, por algum motivo não persistiu no banco. Agora é importante a gente ver o motivo de não ter persistido no banco.

**[01:51]** Porque a gente esteve em um status de 201, mas recebeu um status de 500. Ok. E eu estou passando o nosso testinho, nome, categoria. Teoricamente está ok. É um erro no nosso implementação, pode ser um erro no controle, pode ser um erro lá no nosso use case. E é importante lembrar também, que como se for um erro na nossa camada de domínio, na nossa aplicação. Quanto mais alto o nível do erro, por exemplo, nas nossas identidades. Então se eu mudar alguma identidade, ela quebra muita coisa para baixo. Por isso quando você trabalhar no domínio, que é o que a gente já fez, tem que tomar muito cuidado para evitar o máximo possível de ter erros. Então aqui é o nosso store.

**[02:36]** A gente está passando aqui o nosso create, input, ok. Aqui a gente pode ler os erros do próprio José que ele gera aqui, ou a gente pode ler os erros do Larvel, que ele gera para a gente também. Se eu olhar aqui dentro de store, logs, ele gera esse LarvelLog aqui. Eu não gosto desse LarvelLog, porque ele tem um único arquivo, com todos os erros. É interessante a gente mudar aqui. Se eu olhar aqui dentro de config, fica uma dica para logs também. Config, log. Ele tem algumas opções. Por default é esse stack. Aqui você pode passar várias opções. O stack que eu estou utilizando aqui, por default, é apenas o single, que cria um único arquivo de log. Eu gosto desse aqui, dele. O legal dessa opção é que você pode combinar vários.

**[03:22]** Por exemplo, você pode jogar um log dele para criar vários arquivos ali, para criar um arquivo com os logs da data de hoje. E você também pode jogar para outros canais, como por exemplo lá para o select. Isso é bem interessante. Você joga erros para o select, para não ter erros que estouram na cara do usuário. De todo jeito, é uma história em produção. Mas, por exemplo, você tem esse relatório chegando no select para você em tempo real. Ok? Vou deixar aqui dessa forma. Volto de novo. Gerou o erro. Está aqui, bonitinho. E aqui a gente pode ver exatamente o motivo. Property ID não existe. Olha só. Legal. Vamos ver por quê.

**[04:10]** A gente já viu que é um erro, falando que a nossa propriedade ID não existe. Aí, o que a gente pode fazer? Obviamente, pode utilizar o xdebug para verificar o que está chegando aqui, mas o próprio DB, nesse caso aqui, também vai atender muito bem. Sem problema. Vamos ver o que está chegando aqui. Ou seja, já está retornando lá do nosso domínio da aplicação. Se chegou aqui, ufa! Então, o problema é menor. Mas, eu já sei o que é isso aqui. É só para a gente saber se está chegando aqui mesmo. Ctrl Alt R. Está chegando. Está cadastrando. Certinha. Perfeito. Lindo. Legal. Então, já sabe o que está chegando aqui. Onde está o erro? Aqui.

**[04:55]** Porque a gente está transformando isso em uma colética. Não precisa, gente. Já viu que não precisa. Porque este aqui já é um objeto. E é o que eu preciso no meu resource. Só isso e nada mais. Posso fechar aqui meus logs. Ctrl Alt R. E, vá lá. Certinho. E aqui, inclusive, a gente pode testar a estrutura. Vamos testar a estrutura, como a gente fez nos outros. Vamos testar os fones. JSON. Asset. JSON. Estrutura. E qual que é a estrutura que a gente tem ali? Nós temos o data. Ou seja, retorna para mim o caso de um data. E aqui nós temos o id. Eu preciso do id.

**[05:40]** Eu preciso do name. Eu preciso do description. Eu preciso do executive. E também do readat. O ponto e vírgula aqui. Eu não comentei os primários. E está passando certinho. Está tudo ok. Exatamente como eu preciso. Legal. Vamos ver o que ele fez aqui também. Pode ver lá que deu 7 acertos. Ele fez a verificação para cada itemzinho aqui. Inclusive aqui você pode verificar exatamente qual que é o velho. Ou seja, se o name está batendo. Se o name que está persistindo no banco realmente foi este. A gente sabe que sim. Dificilmente vai ser outro erro diferente. Mas vale testar isso também.

**[06:27]** Aqui a gente pode testar, por exemplo. Com outras opções. Como, por exemplo, aqui a gente está testando. Passando apenas o name. Agora eu vou fazer um novo request. Posso criar um teste específico para este cara daqui. Para testar agora o store com outras variações. Posso fazer aqui dentro também. Dá na mesma. Só que agora o nosso data ali. O que é que eu vou enviar? Vou passar aqui direto os dados. Vou passar o name normal. Para passar pelas validações. Então vai dar um R422. E eu vou passar um description. Aí obviamente fica aquelas questões. Onde você pode passar um description. Aí fica interessante fazer neste cara aqui.

**[07:12]** Um description com mais caracteres. Com menos caracteres. Para fazer com vários caracteres. Você pode utilizar a class str do Largo. E random. Isso ajuda bastante. Aí você passa, por exemplo, com 9000 caracteres. Ajuda demais. Legal? Então aqui na description, vou passar uma description válida. 1010. É o que eu quero que passe. Legal? Vou testar novamente o status. Nesta request nova. Podia até chamar aqui de response. Ops. Vou deixar o response mesmo. Testo o status novamente. E eu vou testar também.

**[07:58]** Esta description. Para ver se persistiu a description correta. Então eu vou fazer um this. Assert equals. O que é esperado? É esperado esta description aqui. Podia até ter armazenado uma variável. E agora eu pego o nosso response. A gente tem o data. Depois do data a gente tem o description. Perfeito. Posso testar também o name. Se eu quiser. Para verificar se persistiu o nome correto. A gente quer uma cobertura maior ainda. Então eu testo o name. Ctrl Alt R. E voilá. Passamos certinho.

**[08:44]** Então veja. Quanto maior o nível de testes que você fez aqui. Maior foi a cobertura. Agora vamos fazer outro teste. Neste mesmo. Vou passar um executivo como falso. Para ver se realmente está persistindo no banco como falso. Passo um executivo. Falso. Por default já sabe que vai persistir como inteiro. Ou seja, como true. Legal? Aqui tem que ser um falso. Aqui eu pego o executivo. Ctrl Alt R. Está passando da mesma forma. Então veja que está persistindo no banco exatamente como deve persistir. Inclusive aqui no caso a gente está verificando o que persistiu no banco, mas o crime retornou.

**[09:32]** Se você quiser verificar o que persistiu no banco. A gente pode utilizar aquele this assert database has. Eu vou verificar na tabela que eu peguei. Aqui eu vou combinar. Vou pegar por exemplo o id. Verificar se persistiu. Eu vou combinar dois itens aqui. Se eu simplesmente pegar os itens como falso. Já vai dar certo, mas eu quero verificar também o id. Então eu pego o id. Que foi persistindo e retornou. Ctrl Alt R. Seja falso. Ou seja o executivo. Executivo. Seja falso. Para ver se realmente persistiu certinho.

**[10:20]** Agora estou verificando no banco. E está passando certinho. Então maravilha. Então a gente tem todas as possibilidades cercadas aqui nesse nosso store. Onde a gente validou todos os cenários possíveis. Então é isso aí e bora para o nosso próximo teste.

---

← [Teste e2e validações de cadastro de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a07-teste-e2e-validacoes-de-cadastro-de-categoria.md) · [Teste e2e atualização de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a09-teste-e2e-atualizacao-de-categoria.md) →
