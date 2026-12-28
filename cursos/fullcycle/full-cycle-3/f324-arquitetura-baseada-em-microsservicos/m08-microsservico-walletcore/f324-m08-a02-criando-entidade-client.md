---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 2
titulo: "Criando entidade Client"
duracao: "10:04"
status: transcrita
conteudo_id: 9641
video_id: "50310294-74eb-4095-94ee-9ecf978ea61c"
temas: []
---

# Criando entidade Client

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Instruções gerais](../m08-microsservico-walletcore/f324-m08-a01-instrucoes-gerais.md) · [Alterando clientes](../m08-microsservico-walletcore/f324-m08-a03-alterando-clientes.md) →

## Transcrição

**[00:00]** Bom pessoal, então agora vamos começar a colocar a mão na massa aqui, tá? Somente para você saber, o Go, ele como qualquer outra linguagem de programação, ele tem um gerenciador de pacotes, vamos dizer assim, para gerenciar as dependências, e isso a gente cria um arquivo, e esse arquivo é o responsável por gerenciar as nossas dependências, tá? Essa é a pegada, mais ou menos como o Node.js tem o package.json, o PHP tem o composer e etc. Legal? No Go, para a gente inicializar o projeto, a gente vai dar um go mod init e a gente vai digitar o nome do nosso pacote, e o nome do nosso pacote a gente vai apontar para o GitHub, então vai ser barra dev fullcycle, tá?

**[00:45]** Eu vou falar de fullcycle microserviços wallet aqui para a gente, tá? Eu acho que dá para a gente utilizar esse nome aqui com tranquilidade. Beleza? Então, a gente tem o nosso primeiro microserviço aqui, vou dar um enter, e você vai perceber que ele criou um arquivinho aqui chamado gomod, onde tem o nome do nosso módulo e a versão que eu estou utilizando no momento da versão Go, tá? Se você não está utilizando essa versão agora, e já tiver, sei lá, 1.20, 1.23, não interessa. Você pode ter certeza que vai funcionar tudo normal na sua máquina, porque o Go tem retrocompatibilidade. Legal? Primeira coisa que eu vou fazer agora aqui é criar uma pasta chamada internal. A pasta internal é para dizer que tudo que a gente está desenvolvendo aqui é específico da aplicação e não vai ser bibliotecas que outras pessoas vão poder baixar e utilizar nos sistemas deles, tá?

**[01:40]** E dentro da pasta internal, eu vou criar uma outra pastinha aqui chamada de entity, somente para a gente mapear as nossas principais entidades que a gente vai ter no meio de todo o processo. O primeiro cara que, obviamente, a gente vai ter no meio de tudo isso é o nosso cliente, o nosso client. Então, eu vou criar aqui um client, o .go, vou criar o nosso package, todo o arquivinho Go tem que ter um pacote, o nome do pacote aqui é o nome da pasta, e agora a gente vai criar o nosso client. O nosso client, no final das contas, galera, ele vai funcionar como uma estrutura, tá? Então no Go a gente consegue criar um tipo de objeto aqui que é chamado de struct, tá? Esse struct, ele não é uma classe, tá? Porque o Go não é orientado a objetos, mas de forma geral é como se ele funcionasse como uma, tá?

**[02:29]** Porque você vai ter propriedades, você vai ter métodos e coisas do tipo. Então eu vou criar aqui, ó, meus primeiros pontos aqui, que eu vou ter um id do meu client, esse id no final das contas vai ser uma string, porque a gente vai trabalhar com uuid, a gente vai ter um email, que a gente vai trabalhar também, a gente vai ter um createdAt, que vai ser um time.time, e um updatedAt que vai ser um time.time aqui também pra gente, legal? Eu tô viajando porque não tem as vírgulas, não sei nem porque eu coloquei, acho que programei demais já hoje, tá? Então essa que é a nossa pegada aqui pra gente.

**[03:15]** Uma outra coisa que a gente vai querer fazer, a gente vai criar uma funçãozinha apenas pra criar um novo cliente quando a gente quiser, tá? Então como que eu vou fazer essa pegada? Eu vou fazer o seguinte, eu vou criar um func newClient, que vai receber um nome, que é uma string, e um email, que é uma string aqui também, e pra criar esse camarada, eu vou retornar aqui no final das contas um client e um erro, né? Então no final do goal a gente pode retornar dois valores na nossa função, e não se preocupa com esse asterisco aqui, é um ponteiro, mas imagine como se ele estivesse entregando um client aqui pra gente agora. Uma outra coisa que a gente vai perceber é que a gente vai precisar de um ID, e por padrão toda vez que a gente criar um cliente, a gente vai criar um ID automático, e esse ID automático vai ser um UUID, tá?

**[04:07]** Então pra isso eu vou utilizar um pacote aqui do Google, tá? Então vai ser, aqui ó, o meu próprio Copilot, ele já me ajudou, e aqui eu vou colocar assim ó, UUID.new.string aqui pra mim, tá? Perceba que o meu Visual Studio tá reclamando aqui porque eu não instalei esse pacote ainda. Então se eu clicar aqui, e dar um quick fix e clicar, ele vai baixar, ou eu posso ir no meu console e dar um go mod tide, que ele vai baixar todos os pacotes que a gente tem em dependência, tá? E agora perceba que ele já funcionou, se você olhar aqui o meu go.mod, ele já tá trazendo a dependência que a gente tá utilizando do UUID, legal? Então agora a gente já consegue criar o nosso cliente, ok?

**[04:54]** Agora, existem alguns pontos importantes que a gente tem que fazer em relação ao nosso cliente, porque ele tem que ter um... ele tem que ser validado de alguma forma, né? Então como assim que a gente pode validar o nosso cliente? Pra nos ajudar um pouco com isso, eu vou fazer o seguinte, eu vou criar um arquivinho aqui de teste, tá? Só pra facilitar um pouco a nossa vida, pra garantir que tudo que a gente tá criando esteja funcionando. Então eu vou criar aqui um pacote, vou dar um import testing aqui pra mim, e agora eu vou criar uma função chamada testCreateNewClient, onde eu vou ter um testinho aqui pra gente, tá?

**[05:40]** E esse teste como é que vai ser? Eu vou ter um client, um error, e aqui eu vou passar um j arroba j ponto com, passando o client e o email, legal? Se a gente encontrar algum erro, a gente vai retornar que teve um problema ao criar cliente, e a gente dá um errorF pro nosso client, pro nosso teste não passar, legal? E agora eu quero garantir, tá, que veio tudo da forma como eu estava esperando. Pra que eu não tenho que ficar fazendo esse monte de if aqui, tá, quando a gente tá trabalhando com Go, existe um pacote muito útil, que provavelmente você vai gostar de utilizar, que é o testify. Esse camarada aqui, ele vai nos ajudar a fazer algo desse tipo, assertNew dessa forma, tá vendo?

**[06:28]** Vou dar um GoModTied pra ele instalar o pacote, pra mim, então já tá nas minhas dependências, tá? E agora o que eu vou fazer? Eu vou fazer as minhas verificações, por exemplo, eu quero garantir que o meu cliente não tá em branco, e eu quero garantir que, por exemplo, o nome do meu cliente é igual a John Doe, e o e-mail do meu cliente é o mesmo que eu vou colocar aqui pra mim, legal? Então se eu clicar aqui e rodar esse teste, ele tem que passar. E agora aqui, a gente já tá vendo que ele não tá passando, porque provavelmente eu fiz alguma besteira, j, arroba, j, ponto com, né? Vamos dar um Enter, então passou aqui esse meu teste, legal?

**[07:15]** Mas eu quero ter uma outra situação assim, outra situação, tá? Que é Functest, create new client when args are invalid, ou seja, quando os argumentos são inválidos aqui pra gente, tá? Então por exemplo, imagina que eu passei o cara sem o nome, tá? Ou passei totalmente vazio, então eu quero ter esse tipo de situação aqui pra mim, tá? Agora, se eu der Enter, o que vai acontecer? Falhou o teste, por quê? Porque mesmo eu não passando nada, provavelmente ele não deu erro, e ele trouxe o cliente pra mim.

**[08:01]** Então significa que eu tenho que implementar uma validação mínima aqui, pra que eu tenha esse tipo de resultado. Então por conta disso, eu vou criar um método aqui chamado, nosso cliente chamado de validate, esse validate aqui, o que ele vai fazer? Ele vai retornar um erro toda vez que ele encontrar algum problema. E agora, o que eu vou fazer? Eu vou fazer um ifzão aqui mesmo pra validar, eu vou fazer if c.name, tá? Se o c.name for igual em branco, eu vou colocar assim, tá? Eu vou dar um return name is required, tá? E ele vai gerar um erro, tá vendo, importou o pacote erro.

**[08:48]** E agora, se acontecer a mesma coisa com o e-mail, eu não tô validando a sintaxe do e-mail, tá? A gente podia até rodar uma regex, alguma coisa, mas a gente não precisa chegar nesse ponto, tá galera? Eu acredito que todo mundo aqui tá grandinho pra entender o que a gente tá fazendo. E agora, o que acontece? Agora que eu tenho essa validação, o que eu posso fazer? Eu posso simplesmente chegar aqui, ao invés de no return, eu posso criar aqui, ó, client dois pontos igual, ou seja, eu crio o meu objeto, primeira coisa, tá? E agora, o que eu faço? Eu dou um client, eu falo que error dois pontos igual é client.validate, e eu verifico. Se recebeu algum erro, né, ele vai retornar o erro e o client vai ser vazio.

**[09:34]** Caso contrário, ele vai retornar o client e o erro vai ser vazio. Então, dessa forma, eu consigo validar, vamos ver se o nosso teste tá passando aqui. Vou dar um enter, passou o nosso teste, então eu consigo garantir que a criação do meu client agora ele tá todo bonitão aqui também pra mim, legal? Próximo vídeo a gente vai fazer uma alteração simples no nosso client, tá? E depois a gente vai pra nossa parte de accounts, beleza? Grande abraço, até o nosso próximo vídeo.

---

← [Instruções gerais](../m08-microsservico-walletcore/f324-m08-a01-instrucoes-gerais.md) · [Alterando clientes](../m08-microsservico-walletcore/f324-m08-a03-alterando-clientes.md) →
