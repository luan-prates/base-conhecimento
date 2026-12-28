---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Continuos Integration"
aula: 4
titulo: "Primeira definição do Github Actions"
duracao: "12:19"
status: transcrita
conteudo_id: 16850
video_id: "67111436-2a77-4b4f-9cee-86e0d4010950"
temas: []
---

# Primeira definição do Github Actions

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Continuos Integration](f405-m09-continuos-integration.md)

← [Entendendo o CI a ser montado](../m09-continuos-integration/f405-m09-a03-entendendo-o-ci-a-ser-montado.md) · [Conhecendo a aplicação escopo do CI](../m09-continuos-integration/f405-m09-a05-conhecendo-a-aplicacao-escopo-do-ci.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos criar a primeira parte da integração contínua com GitHub Actions. Para realizar isso, é necessário criar as pastas .github e workflows na raiz do projeto. Dentro da pasta workflows, se cria any emails que vão corresponder aos fluxos de trabalho, como esse que está aqui, que é o ci.email. Podemos criar quantos IEMs forem necessários, inclusive dá até para fazer execução de tempos em tempos, e você pode fazer qualquer coisa. Qualquer coisa relacionada a esse repositório, pode fazer chamadas externas para poder avaliar qualquer coisa que seja.

**[00:48]** Vamos ver a definição desse IML que corresponde à integração contínua. Nós já temos a definição de várias coisas nesse arquivo. Primeiro, o nome dele, que é o nome que vai aparecer, que serve como uma identificação. E na parte do on, é definido quando esse fluxo vai ser disparado. Ele vai ser disparado quando acontecer um push para a branch main, é possível definir mais branches. E quando tiver novas tags, que as tags sejam no formato v, asterisco, ponto, asterisco, ponto. Então teríamos um v, um ponto zero, ponto zero. Logo nesse sentido. E também quando acontecer uma pull request para a branch main. Isso aqui é muito comum. Nós queremos acionar quando alguém está querendo fazer um merge para a branch específica. Eu quero rodar esse fluxo de trabalho.

**[01:52]** Enfim, no on definimos quando esse fluxo de trabalho é disparado. Logo em seguida, tem a definição das variáveis de ambiente que vão ser globais a toda execução que vai acontecer. Isso é interessante para evitar erros de digitação. Podemos colocar valores que serão reutilizados ao longo do fluxo que está presente aqui em jobs. Essas variáveis de ambiente são abertas, então não é recomendado que você defina uma variável de ambiente como um token ou senhas que forem necessárias Isso que é uma dica importante porque se você definir aqui ela fica aberta a qualquer etapa que vai ser executada. Então definimos o registry que vai ser o docker.io que vamos subir no docker hub, o username da minha conta que é argentinaluiz e o imagename que é argentinaluiz barra docker traço prod então esses valores ficam fáceis de ser utilizados. Logo em seguida temos os jobs. É aqui que vamos definir todas as tarefas que serão executadas. Podemos ter N jobs, quantos forem necessários, pode ter execuções paralelas, enfim. Temos apenas esse CI definido.

**[03:19]** Todo job roda em uma máquina. Esse runs on define exatamente o ambiente que vai ser executado. Se é Windows, se é Linux, aqui no caso está usando Ubuntu Latest, que é muito comum de ser utilizado. Então já vem com CPU e memória definido. Tem outros ambientes com mais CPU e memória dependendo da sua necessidade em steps se define as etapas desse job que eu nomei como CI então aqui nós temos três etapas definidas aqui nós podemos usar as famosas actions ou apenas fazer comandos comandos e actions misturados enfim que for necessário cada etapa ela tem um nome Um uses define o uso de uma action ou podemos apenas colocar um comando para poder ser executado. Essa primeira etapa que define o checkout do repositório usa uma actions que é provida pelo próprio GitHub que começa com actions barra checkout.

**[04:32]** Toda action vai ter um prefixo, às vezes ela pode começar com actions, ou pode começar com outro, dependendo de como ela foi definida, aonde ela está. Então, isso aqui vai fazer um git checkout, exatamente relacionado à branch que nós estamos, ou qual é o código relacionado ali no momento, se for a pull request, relacionado com a pull request, para deixar o código disponível. Logo em seguida, tem o setup do docker buildx. Veja que a action já é diferente, é o docker-setupbuildxaction, versão 3. Então isso aqui vai instalar o docker, mas a configuração do buildx Se não fizéssemos isso aqui, seria necessário instalar tudo manualmente. Então a action já defina, já embute toda essa lógica. E logo em seguida fazemos o login com o docker engine, porque aqui nós temos exatamente essa ferramenta e será necessário fazer o login para fazer push, para trabalhar com o docker scout.

**[05:46]** senão não precisaríamos fazer esse login. Essa aqui é a nossa primeira definição. Ainda falta fazer uma configuração, mas eu queria mostrar, além disso, o Marketplace mais uma vez, porque, no caso... Vamos pegar aqui o setup primeiro, o setup do buildx. Aqui temos a documentação, ele vai explicar o que vai fazer, vai dar um exemplo também. Mas é possível, no caso da Docker, vir no GitHub dela e digitar action. Todas as actions estão disponíveis. A de login, que nós usamos. Essa build push action, nós vamos usar também. A bake vai ser utilizada. Metadataction também vai ser. Enfim, você consegue ver aqui pela...

**[06:42]** pelo próprio repositório. Ele é apontado lá para o Marketplace. Mas aqui nós precisamos definir o password para poder fazer o login, porque nessa action de login que está definida, passa-se qual é o registro, que é o próprio docker.io que vai apontar para o docker-hub. Usuário docker username já está definido como argentina-luiz. E o secret vai ser um token, nós não vamos usar o password aqui. É arriscado. Podemos chegar na conta do docker, em Account Settings, em Personal Access Token, e gerar um novo token. Vamos colocar aqui, Pro de teste com inspiração de 30 dias. E como esse token vai ter que dar permissão de escrever no Docker Hub, vamos colocar aqui de... Poderia colocar só de leitura e escrita.

**[07:50]** Ele não vai excluir nada, eu vou colocar somente esse ponto, ele vai expirar em 30 dias, não tem problema até vazar depois E agora eu vou criar um novo repositório e aqui eu quero chamar atenção porque não vai ser o repositório oficial do curso porque em um determinado momento vamos precisar gerar o sarif e nessa organização code.edu Eu tenho já um plano pago já com essa parte ativada. O código-fonte oficial vai para o repositório que está em DevFullCycle. Mas o teste que nós vamos realizar durante esse capítulo vai ficar nesse repositório. Então você pode acessá-lo porque ele será público. Eu vou até criar aqui um Miro como uma outra parte para poder fazer o push, porque o repositório oficial está aqui. Então, depois de ter feito isso, nós vamos fazer o commit desse CI, e agora eu posso fazer git push mirror main ele vai subir pela primeira vez porque não tem nada nesse repositório que eu acabei de criar mas eu já posso acessá-lo porque eu vou pegar aquele token que eu copiei aqui na parte de settings em actions

**[09:43]** Na verdade não é em actions, é secrets, depois em actions. Temos aqui repository secrets. Então vou colocar o meu valor, na verdade eu copiei outra coisa por cima. Então aqui vem o valor e o nome do secret. Isso aqui é uma boa prática, porque é uma informação sensível, então ela fica disponível nessa variável pré-definida. Ela não é acessível via variável de ambiente. Até mesmo se eu tentar fazer um echo dessa variável, tentar fazer alguma coisa nos logs, ele vai fazer uma obfuscação. Então, é recomendado que você use secrets. Pronto.

**[10:37]** Aqui ele já deve ter executado a primeira vez, e claro que ele vai mostrar um erro, porque ele está requerendo o password. Ele vai tentar passar o password que na verdade ele nem mostrou aqui, mas vai ficar como vazio. Então, eu posso apenas fazer um rerun de todos os jobs. E agora vamos ver se ele vai mostrar os logs. Então, aqui na parte de actions, temos todos os logs do que vai sendo executado. Aqui o setup do build.exe, ele vai mostrar a versão do Docker e várias outras informações. Tudo isso é muito rápido. E agora tem muitos logs aqui que eu me perdi. Então, o login aconteceu com sucesso agora.

**[11:30]** depois ele tem esses posts qualquer coisa é que a action ela pode às vezes depois que ela terminou de ser executada é fazer limpezas executar coisas pós a execução que foi determinado então esse post é para poder finalizar a execução da action que ele executa tudo aí depois vem uma série de post então tem um post log do dockerio post log do setup enfim tem então temos aqui a nossa primeira nosso primeiro teste primeiro contato com o GitHub action deu certo fizemos aqui a nossa primeira etapa né se torna tudo muito simples uma vez que nós temos variável de ambiente e o secrets e também seguro

---

← [Entendendo o CI a ser montado](../m09-continuos-integration/f405-m09-a03-entendendo-o-ci-a-ser-montado.md) · [Conhecendo a aplicação escopo do CI](../m09-continuos-integration/f405-m09-a05-conhecendo-a-aplicacao-escopo-do-ci.md) →
