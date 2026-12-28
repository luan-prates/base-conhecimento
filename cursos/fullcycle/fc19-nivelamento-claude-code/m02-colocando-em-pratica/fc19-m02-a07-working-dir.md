---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Claude Code"
modulo: "Colocando em prática"
aula: 7
titulo: "Working dir"
duracao: "06:51"
status: transcrita
conteudo_id: 18399
video_id: "24d66a70-d763-4a63-9763-c95be979c4e5"
temas: []
---

# Working dir

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Claude Code](../fc19-nivelamento-claude-code.md) › [Colocando em prática](fc19-m02-colocando-em-pratica.md)

← [Goal](../m02-colocando-em-pratica/fc19-m02-a06-goal.md) · [Loop](../m02-colocando-em-pratica/fc19-m02-a08-loop.md) →

## Transcrição

**[00:00]** Bom pessoal, então agora a gente vai falar de uma outra funcionalidade do Cloud Code que, sem dúvidas, você vai precisar de utilizar em um momento, que é um carinha que se chama Edgear. Mas antes da gente utilizar ela de fato, eu queria passar um pouco do porquê ela é importante, como é que vocês podem utilizar e mostrar também as dificuldades que você vai enfrentar ao não utilizá-la, beleza? Primeira coisa, o que é esse tal de Edgear? Para a gente exemplificar isso para vocês, o que eu fiz? Eu gerei, via Cloud Code, dois projetos distintos, simulando basicamente um back-end e um front-end. Então, eu tenho aqui o meu Storefront, que é o meu projeto web, e eu tenho aqui o meu Pricing Lib, que é a minha API.

**[00:47]** Se eu dou um PWD, você pode reparar que eu tenho este diretório, repare que está aqui dentro, e se você reparar, aqui no meu Storefront, eu estou um diretório abaixo. Então, eu estou em locais totalmente diferentes e esse é o ponto. No dia a dia, a gente vem trabalhando com múltiplos projetos. Alguns a gente utiliza Monorepo. A gente tem essa separação, de fato, eu tenho um projeto específico para back-end, um projeto específico para front-end, e eu posso ter N projetos específicos totalmente separados em locais separados. E é exatamente aí que entra este conceito de Working Directory, que é o que o comando Add Year vai resolver.

**[01:36]** A ideia por trás deste comando é que a gente consiga trazer o contexto de um outro projeto, quando necessário, em apenas uma única sessão, mesmo que esteja em locais físicos, em diretórios totalmente diferentes. E para demonstrar isso na prática para vocês, o que eu vou fazer? Eu vou voltar dentro do meu Storefront, vou iniciar o Cloud aqui dentro, ok? E aí eu tenho já o meu Cloud dentro do Storefront. A minha API está em outro local. Então, eu já tenho preparado aqui um prompt e esse prompt é responsável por adicionar uma funcionalidade. Essa funcionalidade é uma implementação de desconto no catálogo de serviço, de produtos que a gente desenvolveu neste pequeno demo.

**[02:28]** Então, eu vou colar esse prompt aqui. E aí vocês podem perceber que é exatamente aquilo que eu falei. É um produto e esse produto vai ter um percentual onde eu posso aplicar o meu desconto. Então, como vocês podem perceber aqui, o que aconteceu? Ele tentou localizar o Pricing Lib que se encontra em outro local e ele não conseguiu. E aí eu posso fazer duas coisas. A primeira é deixar ele... para buscar em qualquer outro local, só que isso feriria diversas políticas de segurança que você tende a utilizar. Além disso, gastaria bastante token. E é exatamente por isso que existe o nosso Working Directory, porque através dele a gente consegue unificar isso dentro de uma única sessão.

**[03:17]** Ou seja, imagine que eu tenho o meu backend e o meu web. Ambos em qualquer local físico da sua máquina, em qualquer diretório e tudo mais. E eu tenho a necessidade, como mostrei para vocês, de realizar alterações nos dois locais. Para que eu não precise ficar abrindo dois clouds diferentes, preparando tasks, planejamento específicos de cada item, com chances de erro, obviamente, o que eu posso fazer? Eu posso trabalhar com esse conceito. De Working Directory. Por quê? Porque eu consigo puxar o contexto. De um projeto. E adicioná-lo dentro da seção de outro. Desta forma, eu consigo fazer a alteração. Em um único local. Concentrando. Melhor dizendo. Em um único local. Em uma única seção. Cloud. A alteração completa. Em ambos os locais. Para isso. O que eu vou fazer?

**[04:05]** Eu vou fazer aqui. Um no. E vou vir com o comando. Add Dear. Ao trabalhar com este comando. Eu tenho que vir para cá. Colocar aqui um pwd de novo, vou copiar este cara e jogo para cá. Ele vai pedir se eu quero relembrar somente esta seção ou adicionar isso do settings local do storefront e lembrar a nível de diretório. Então sim, vou lembrar a nível de diretório, já mostro lá o settings.locals e agora vou rodar exatamente o mesmo prompt. Vamos ver o que vai acontecer. Olha só, ele já conseguiu. Encontrar, porque agora nós temos o working directory, então ele já puxou o contexto lá do meu projeto backend.

**[04:53]** Dessa forma, o que vai acontecer? Ele vai conseguir ler os dois em paralelo e executar as alterações necessárias em paralelo. Vamos aguardar aí para a gente entender o que vai acontecer ao final disso. Enquanto ele está fazendo, o que a gente pode fazer é vir aqui e dar uma olhada no nosso .cloud settings local.json. E aí, olha só o que aconteceu aqui. Eu tenho a presença dessa configuração, que é o Additional Directories. E olha só o que ele tem aqui. É o nosso backend, que é aquilo que eu havia falado para vocês. Então, ele salvou dentro deste arquivo e agora ele sabe que todas as vezes que eu for trabalhar dentro do diretório Storefront, eu tenho que trazer este contexto, para dentro da minha sessão, porque daí muito provavelmente eu vou fazer alterações, vou precisar fazer alterações nesses dois locais, beleza?

**[05:46]** Vamos verificar aqui o que ele está pedindo, show de bola, agora vamos aguardar a finalização. Bom galera, então temos aqui o resultado, vamos verificar o que aconteceu. Então ele já alterou lá no meu backend, veja bem, e já alterou aqui no meu frontend. Falou aqui que está precisando de algo para destravar, Ah, ok. Basicamente aqui, o que ele falou é porque ele está rodando ali o type check, como se o pricing lib fosse um módulo, e na verdade não é. Isso aí, ajuste de prompt, ajuste de configuração. a gente teria o resultado esperado, beleza? Mas o foco aqui não é nem fazer rodar e tudo mais, e sim mostrar para vocês a ideia por trás dessa convenção de se trabalhar com múltiplos projetos e a necessidade que você tem de ter vários working directories nos quais...

**[06:40]** você consegue trazer o contexto para uma única sessão e efetivar as suas mudanças quando necessário. Beleza? Uma dica muito válida para quem trabalha com N projetos.

---

← [Goal](../m02-colocando-em-pratica/fc19-m02-a06-goal.md) · [Loop](../m02-colocando-em-pratica/fc19-m02-a08-loop.md) →
