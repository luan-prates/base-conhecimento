---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Introdução"
aula: 2
titulo: "Definção de um sistema monolitico"
duracao: "06:14"
status: transcrita
conteudo_id: 16786
video_id: "a9879b68-e67f-4b75-9e05-46585b19ca46"
temas: []
---

# Definção de um sistema monolitico

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Introdução](f422-m01-introducao.md)

← [Introdução e pré-requisitos](../m01-introducao/f422-m01-a01-introducao-e-pre-requisitos.md) · [Problemas de um Sistema Monolítico](../m01-introducao/f422-m01-a03-problemas-de-um-sistema-monolitico.md) →

## Transcrição

**[00:00]** Pessoal, para nós começarmos, eu gostaria de trazer a definição do que é um sistema monolítico. Eu acredito que você já saiba o que é, eu acredito que você já tenha essa intuição, porém, eu quis trazer aqui de uma maneira mais formal. Bom, o sistema monolítico, ele consiste em uma única unidade de implantação. Ou, em outras palavras, todas as funcionalidades do sistema são implantadas juntas, elas não são implantadas de forma separada, em momentos distintos, tá? Elas são implantadas sempre juntas. Para nós entendermos um pouquinho melhor, nós vamos falar dos dois tipos principais de sistemas monolíticos. Nós temos aqui os sistemas que são implantados em um único processo. Nós podemos imaginar aqui uma aplicação web desenvolvida em qualquer linguagem que está escutando ali as requisições na porta 80, as requisições HTTP na porta 80. Para nós fazermos a implantação dessa aplicação em uma máquina virtual, em uma AWS, por exemplo, nós vamos criar um único package, então nós vamos compilar o projeto, criar um package, claro, falando de uma linguagem compilada, tá?

**[01:04]** E nós vamos subir para essa máquina virtual. Um processo, então, irá ser iniciado nessa máquina virtual, vai fazer o bind ali com a parte 80 e vai começar a ouvir as requisições. O mesmo vai acontecer se você estiver trabalhando aí com uma linguagem que não é compilada, tá? Bom, então quer dizer que a sua aplicação, que o seu web server está rodando em um único processo, está respondendo as requisições a partir daquele único processo. Bom, se a sua aplicação cresce, ou se, na verdade, a carga de trabalho da sua aplicação aumenta, a quantidade de requisições aumenta, você pode, então, criar cópias desse processo. Você pode criar instâncias da sua aplicação, sejam na mesma máquina virtual, escutando ali as requisições de uma outra porta, ou então em outras máquinas virtuais, tá? Você coloca um load balancer, e esse load balancer vai distribuindo a carga para todas essas instâncias, para todas essas máquinas virtuais, onde o seu processo está rodando.

**[02:03]** Você tem várias instâncias do processo, porém todos esses processos são a cópia um do outro. Eles estão fazendo exatamente a mesma coisa, tá? Então, nesse caso, você tem um sistema monolítico, independente de quantas instâncias da sua aplicação estejam executando. Por outro lado, nós temos também os monolíticos distribuídos, onde a coisa é um pouquinho diferente, tá? Você tem processos diferentes. Então, vamos pegar aqui um exemplo. Nós temos aqui a nossa aplicação, o nosso Web API, então eu vou utilizar aqui o mesmo exemplo, rodando na VM1. Você poderia ter várias instâncias dessa aplicação e outras VMs, mas vamos considerar aqui a nossa aplicação rodando na VM1. Essa aplicação, ela tem a funcionalidade de permitir o cadastro de usuários, por exemplo.

**[02:49]** Porém, agora nós temos a necessidade de realizar um cadastro em batch. Agora o usuário pode fazer a importação de uma planilha de Excel, por exemplo, com milhares de usuários. Bom, nesse caso, eu não quero que o usuário faça a importação aqui para a minha Web API e que ele fique esperando que todo o cadastro, que toda a importação aconteça e eu deixo ali o usuário preso esperando essa importação. Não. Eu quero que esse processo aconteça em... em um processo em background, eu quero que ela aconteça ali em plano de fundo, e depois que a aplicação terminar o processamento, o usuário então será notificado por e-mail, por exemplo. Nesse caso, eu vou fazer o seguinte, eu vou criar ali um outro processo, na verdade eu vou criar um console application, por exemplo, que vai executar em uma outra máquina virtual, ou poderia inclusive executar aqui na VM1.

**[03:46]** Observe que agora eu não tenho mais um processo que ele está ouvindo as requisições na porta 80. Não, agora eu tenho simplesmente uma aplicação do tipo console que subiu, que está executando ali em background, num loop infinito, verificando se há um arquivo importado, se foi adicionado um arquivo em um determinado diretório. Porém observe que as camadas de aplicação e domínio que eu ilustrei aqui, poderiam ter mais camadas, poderia ser aí... Poderíamos estar falando de uma aplicação que nem segue, uma arquitetura em camadas, enfim. Mas o core aqui da aplicação, onde existem as nossas regras de negócio, é exatamente o mesmo. E é por isso que quando nós alteramos qualquer coisa aqui no core da aplicação, nós fizemos qualquer alteração no nosso código-fonte, nós precisamos implantar tanto a nossa Web API em todas as VMs em que ela estiver sendo executada, como também a nossa console application em todas as VMs em que elas estiverem sendo executadas, tá? Então, nós temos aqui um único processo de implantação, ainda que esses processos não sejam exatamente as cópias uns dos outros. Novamente, aqui nós temos uma aplicação web escutando uma determinada porta, aqui nós temos uma console application que não está escutando porta nenhuma, que é um processo diferente desse, ainda que o core seja o mesmo, tá?

**[05:06]** Mas o que define que nós estamos falando aqui de um sistema monolítico é que quando eu vou realizar a implantação, fazer o deploy, eu faço o deploy junto. Então, eu derrubo todas as instâncias da minha Web API, todas as instâncias do meu console application, e eu então substituo por aquela nova versão da minha aplicação. Então, essa é a definição de um sistema monolítico. Não importa quantos processos diferentes você tenha executando, em quantas máquinas virtuais diferentes você tenha executando, isso não interessa. O que interessa é que o seu processo de deployment acontece de forma única, acontece de uma única vez. Certo? Então, na próxima aula, nós iremos falar um pouquinho mais sobre os problemas de uma aplicação monolítica. Na verdade, como eu já disse, várias aplicações monolíticas estão executando sem nenhum problema, não existe nenhum problema com isso, porém, pode chegar em um determinado ponto em que seja insustentável manter a sua aplicação como sendo um sistema monolítico. Porém, nós falaremos mais em detalhes sobre isso na próxima aula. Vejo você lá.

---

← [Introdução e pré-requisitos](../m01-introducao/f422-m01-a01-introducao-e-pre-requisitos.md) · [Problemas de um Sistema Monolítico](../m01-introducao/f422-m01-a03-problemas-de-um-sistema-monolitico.md) →
