---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Sistemas de arquivos"
aula: 7
titulo: "Consideracoes-finais"
duracao: "11:52"
status: transcrita
conteudo_id: 14594
video_id: "03b64fcd-4630-46d8-8882-3791d8286c0a"
temas: []
---

# Consideracoes-finais

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Sistemas de arquivos](f404-m04-sistemas-de-arquivos.md)

← [Resumindo todo conteúdo do curso](../m04-sistemas-de-arquivos/f404-m04-a06-resumindo-todo-conteudo-do-curso.md) · [Referências e materiais adicionais](../m04-sistemas-de-arquivos/f404-m04-a08-referencias-e-materiais-adicionais.md) →

## Transcrição

**[00:00]** Bom, pessoal, o nosso curso aqui está chegando ao fim, mas eu tenho algumas considerações finais aqui para fazer para você. Pessoal, o mundo dos containers não tem mais volta. Eu falei isso diversas vezes. Mas eu queria deixar bem claro, apesar de que tudo que a gente falou, a gente traz bastante benefícios do que os containers fazem como ele mudou a forma de a gente trabalhar e também não só como executar aplicações mas também como a gente consegue desenvolver quando a gente começou no passado a trabalhar com containers, a maior dor naquele caso não era no mundo do desenvolvedor.

**[00:53]** Era no mundo muito mais na área de administração, na área do sysadmin, do cara que roda a aplicação. Gastar menos recurso, ter mais isolamento, não depender de virtualizar tudo, ter que reiniciar, fazer gerenciamento de versões, rodar tarefas e tudo mais nas máquinas virtuais. Existem diversas ferramentas que ainda são muito utilizadas para conseguir fazer atualizações em sistemas operacionais, rodar tarefas como um Ansible da vida, mas é interessante que depois que os containers surgiram, a gente começa a perceber que até mesmo ferramentas como um Ansible da vida, eu não sei se você já teve contato com esse cara especificamente, mas ele não está sendo tão mais utilizado como era antes, porque a gente acabou tendo a necessidade de ter menos máquinas virtuais.

**[01:53]** Isso que eu estou falando pode ser 100% contestado? Sim. Quando eu quero dizer criação de menos máquinas virtuais, não quer dizer que na nuvem a gente não tenha máquinas virtuais, e a gente sabe que tem, e a gente sabe que os nossos containers, o nosso Kubernetes da vida, etc, rodam normalmente em cima de uma virtualização, tá? Mas o grande ponto aqui, quando eu quero dizer sobre rodar em menos máquinas virtuais, é que antigamente, pra cada aplicação que você tinha, era uma máquina virtual. Se eu queria escalar minha aplicação, eu tinha que criar diversas máquinas virtuais e botar atrás de um load balancer. Hoje em dia eu não preciso mais isso. Com um cluster Kubernetes, por exemplo, eu consigo rodar uma infinidade de containers com algumas, depende da quantidade, alguns nós do Kubernetes.

**[02:49]** Então, eu não preciso ter mais uma máquina para cada cara. Agora, conforme o tempo foi passando, o container virou uma realidade para o desenvolvedor. E é esse ponto que eu quero deixar claro para você. Desenvolver hoje sem a utilização de containers, é que nem você trabalhar sem sistema de versão, com controle de versão como Git. Então, eu quero reforçar isso para você. Use, como desenvolvedor, containers logo no processo de desenvolvimento. Porque quando você empacotar a sua aplicação, isso cair na sua pipeline de CICD, isso for implantado, a chance de dar uma besteira é muito menor.

**[03:37]** O que eu percebo hoje em dia é que muitos devs não ainda utilizam containers em ambiente de desenvolvimento, tá? E os containers, normalmente, eles são utilizados mais para aquele outer circle que faz com que a gente tenha, né, mais facilidades para fazer o deploy das aplicações. O mundo mudou, container agora também é para o mundo desenvolvimento. Mas, como qualquer tecnologia, galera, não é a solução para todos os casos. Existem muitas soluções que não necessariamente elas precisam ou elas rodarão necessariamente em containers.

**[04:24]** Claramente, se você pegar algumas ferramentas ou elas rodarão necessariamente em containers. Claramente, se você pegar algumas ferramentas, e talvez quando você esteja assistindo esse vídeo, eu não digo que isso não vai ser mais verdade, mas, assim, eu vou dar um exemplo claro para vocês. Banco de dados Oracle, por exemplo. A gente sabe que a Oracle é uma monstra na hora de trabalhar com banco de dados. Mas o mais interessante é que, por exemplo, a solução de banco de dados da Oracle não é apenas o software. A Oracle ela consegue ter ali, vamos dizer, hardware próprio, customizado para tirar mais daquele banco de dados. Então, esses tipos de coisa, a gente tem que entender que, eventualmente, nós vamos poder cair em situações que não necessariamente o container vai ser 100% da solução.

**[05:17]** Acredito que, para o futuro, isso possa mudar, acredito, tá? Mas é muito interessante você ver que existem ainda soluções bare metal, onde você não roda nem virtualização, que é só aplicação pura rodando ali num sistema operacional, tá? Mesmo com acesso HD instalado na barriga da máquina, como normalmente isso normalmente a gente fala isso no dia a dia, não sei se já ouviu falar esse termo, tá? Então, assim, aplicações no dia a dia, coisas naturais, né? Eu acredito que container, assim, não é nenhuma novidade mais, tá? Não é nenhuma novidade, né? Eu falei pra vocês Docker 2015 e tudo mais, o LXC, LXC, atrás disso ainda, né? Eu falei pra vocês Docker 2015 e tudo mais, o LXC, LXC, atrás disso ainda, né? Então, container já é realidade, mas saiba que não existe salvador da pátria no mundo da tecnologia, tá? Container mudou o jogo, mas não é o salvador da pátria, tá? Se fosse, né? A gente nem mais nos cloud providers teríamos opções de criar máquinas virtuais.

**[06:28]** Seria totalmente com apenas containers. Ou, até mesmo, muitos cloud providers hoje oferecem também a opção de você criar uma máquina ali bare metal mesmo, sem você precisar ter essas interferências de containers, virtualizações e coisas desse tipo. Então, sempre leve isso em consideração. Não fique cego por uma única tecnologia. Existem tecnologias que viraram padrão como containers? Sim. Mas sempre lembre, quando você está dentro de um ambiente, não adianta você dar uma de fanático e falar, vamos para a container, tá? Vamos imaginar que você trabalha em um banco muito grande.

**[07:13]** O banco tem sistemas rodando com mainframes lá, rodando COBOL desde 1970, tá? Você como tech lead, arquiteto, não interessa senior, não interessa qual o cargo que você está tech lead, arquiteto, não interessa senior, não interessa qual o cargo que você tá colocando, saiba que não é porque a sua empresa não usa container que ela tá errada, ou que ela tá totalmente obsoleta, não. A maioria das vezes existem ali no final das contas, decisões de negócio, decisões de orçamento, tá? E também decisões de momentos de modernização de infraestrutura. Provavelmente bancos ou grandes empresas possuem algumas infraestruturas que eles já pagaram, eles têm data center próprio, eles têm softwares que foram desenvolvidos e que estão extremamente estáveis e que muitas vezes não vale a pena fazer atualizações.

**[08:10]** Obviamente que nos últimos anos, empresas como essas criaram diversos mecanismos para modernizar a sua arquitetura total, de forma geral, para quê? Para conseguir acompanhar mais tendência, pra conseguir economizar mais a longo prazo e coisas do tipo. Mas, novamente, não existe preto no branco. Existe o contexto que você está ali vivendo. Então, não é porque se a sua empresa não está usando container naquele sistema, que você vai rodar baiana ou qualquer coisa desse tipo, tá? O que vai acontecer no final das contas é fazer simplesmente a ponderação em relação ao negócio. É muito bom usar as tecnologias mais modernas, é maravilhoso, começar um projeto no zero é maravilhoso, tá?

**[09:02]** Mas nem sempre isso é possível, nem sempre isso é necessário, tá? Mas nem sempre isso é possível, nem sempre isso é necessário, tá? E às vezes a decisão não é nossa, tá? Agora, é por conta disso que você não vai aprender e não vai utilizar? Não. A dica que eu dou sempre pra você é não importa aonde você vá, existem sempre duas coisas que vão ficar, tá? Até rimou, a ideia não era rimar, tá? Primeira coisa é que empresas passam, pessoas ficam, tá? Isso é um ponto importante. E o segundo ponto é, você não deve terceirizar a sua carreira para uma empresa.

**[09:49]** Não é a empresa que vai ditar o que você vai aprender ou não aprender. Não é porque a empresa tem um sistema de 1970 que você não vai aprender as tecnologias novas. Eu conheço inúmeras pessoas que trabalham muito tempo numa empresa, acabaram se acomodando, e daí o que aconteceu no final das contas? Elas simplesmente ficaram pra trás. A empresa passou, ela ficou, mas ela não evoluiu, e agora, pra conseguir emprego, entrar no mercado, ela tem que aprender tudo de novo. Quando eu falo tudo de novo, é que é muito difícil você ter parado, sei lá, no PHP 3 e depois de uma hora para outra você está num ambiente onde você tem todos os recursos e nuances das tecnologias modernas.

**[10:43]** Você fica bem para trás. Então, toda vez que você estiver estudando, independente de containers, tenha essa reflexão. Garanta que você não está desatualizado, mas também garanta que você vai conseguir fazer o melhor serviço pra honrar o ambiente de trabalho que você tá e que tá confiando aí em você. Fechou? Galera, espero que você tenha aí curtido essa experiência desse nosso curso. Não é algo tão usual nos dias de hoje ter algo focado muito mais em teoria nesses aspectos, mas eu acho que você que quis se aprofundar aí nesse mundo de containers, pelo menos isso foi uma introdução que agora consegue fazer com que você, com um faroletinho, consiga se aprofundar ainda mais caso algum dia, sei lá, você queira trabalhar na Docker ou qualquer coisa desse tipo, né?

**[11:36]** Mas pelo menos agora você tem uma visão mais geral de toda aquela mágica que acontece por trás quando a gente dá um Dockercker run, por exemplo. Fechou? Um grande abraço para vocês, foi um prazer conseguir ministrar isso aqui para vocês e até mais.

---

← [Resumindo todo conteúdo do curso](../m04-sistemas-de-arquivos/f404-m04-a06-resumindo-todo-conteudo-do-curso.md) · [Referências e materiais adicionais](../m04-sistemas-de-arquivos/f404-m04-a08-referencias-e-materiais-adicionais.md) →
