---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Sistemas de arquivos"
aula: 3
titulo: "Sys, mqueue e debugfs"
duracao: "08:22"
status: transcrita
conteudo_id: 14589
video_id: "bf453970-7437-4655-baf6-07c7c427688e"
temas: []
---

# Sys, mqueue e debugfs

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Sistemas de arquivos](f404-m04-sistemas-de-arquivos.md)

← [Entendendo tmpfs e procfs](../m04-sistemas-de-arquivos/f404-m04-a02-entendendo-tmpfs-e-procfs.md) · [Mais sobre sistema de arquivos](../m04-sistemas-de-arquivos/f404-m04-a04-mais-sobre-sistema-de-arquivos.md) →

## Transcrição

**[00:00]** Bom, pessoal, a gente falou um pouco sobre o TMPFS, a gente falou também sobre o PROC C, né? Esses caras são extremamente importantes, né? Como eu acabei colocando, esse PROC C é um... Esse PROC C não, PROC FS, né? Pra gente conseguir ver os processos detalhados e etc. Mas, o que que acontece? A gente tem um outro cara, tá, de sistema que acaba complementando um pouco mais, por exemplo, esse PROC, tá? E esse cara aí, no final das contas, é o SISFS, tá? E, na realidade, o que que esse cara faz? Ele também é um pseudo-sistema de arquivo que ele usa pra expor informações sobre os dispositivos do sistema e as relações entre esses caras, tá?

**[00:50]** Ele permite que o kernel e o hardware do sistema, eles possam ali ser, vamos dizer, explorado, tá? Através de uma interface de arquivos. Ele consegue deixar a visualização disso tudo de uma forma muito mais fácil, porque ele cria diretórios específicos para cada área. Então, isso é um ponto importante, e é interessante você saber que toda vez que eu monto algo no barra SIS, se você for lá no Linux, o que acontece? Ele tem uma estrutura muito melhor para a gente entender ali os dispositivos do sistema, tá? Ele permite também que a gente consiga ver informações de hardware, tá? E módulos específicos também que a gente tem ali no kernel. Eu poderia dizer que o SIS aí, nesse caso, ele complementa o que a gente tem ali no PROC.

**[01:41]** O PROC, ele tem muita informação, mas eu diria que o foco maior dele é em relação a parte de processos, tá? Então isso é um ponto importante. Já no SIS, por exemplo, a gente tem, por exemplo, o barra SIS, barra CLASS, tá? Que acaba tendo ali sendo uma classe de dispositivo de rede, pra eu conseguir acessar o disco também, tá? Eu tenho o SIS barra bloc, que é uma informação sobre os dispositivos também de discos, barra partições, eu tenho o SIS barra devices, né? Onde a gente consegue estruturar, né? Tudo que tá de dispositivo conectado no sistema de uma forma, com uma hierarquia muito mais clara, tá? Então o SISFS, nesse caso, ele acaba fazendo com que nós tenhamos um complemento do PROC, tá?

**[02:32]** Eles são montados de forma independente ali pra gente, tá? Então é importante que fique claro isso aí pra vocês, tá bom? E agora, a gente tem um outro cara que ele é importantíssimo, tá? Que é chamado de MQ, tá bom? E agora, a gente tem um outro cara que ele é importantíssimo, tá? Que é chamado de MQ, tá? O MQ, né, somente pra você se ligar, né? Q em inglês é fila, né? E os sistemas de arquivos e também o sistema operacional, eles têm processos que se comunicam, tá? Então, muitas vezes eu tenho um processo que tem que mandar informação para um outro processo, isso aí precisa acontecer também, né, de forma assíncrona, então a gente tem como se fosse uma mensageria de comunicação entre processos, tá?

**[03:23]** Então, ele trabalha basicamente no padrão ali de entre processos, tá? Então, ele trabalha basicamente, né, no padrão ali de POSIX, tá? Não sei se você manja o que é POSIX, mas o POSIX é Portable Operating System Interface, tá? Então, é um padrão de comunicação entre processos, tá? Ou seja, um processo consegue mandar informação para outro processo de uma forma muito mais organizada e consegue garantir a compatibilidade nos sistemas, normalmente Unix-like, por exemplo. Então, isso é importante. Onde é montado o MQ? Barra dev, barra MQ, ali no nosso caso, nos nossos containers. Então, o MQ é um sistema de arquivos utilizados para comunicação entre processos. Toda vez que você vê IPC, significa Inter Process Communication, tá?

**[04:13]** Comunicação entre processos. Ele cria aí um sistema de mensageria, tá? Ele fica montado no barra dev barra MQ, ali para a gente. E tem um ponto importante também aí, antes da gente entrar no último cara aí, que é o debug.fs, tá? O MQ, ele tem algo importante, tá? Que é o seguinte, toda vez que a gente precisa analisar e verificar processos do sistema operacional, a gente tem lá no barra PROC. Agora, como esses processos se comunicam, quando eu preciso jogar uma coisa de um processo para o outro, quem faz isso é o que está ali no nosso MQ. Inclusive, existem configurações que podem ser feitas e coisas desse tipo. É importante você saber que esse cara existe e ele é montado ali para a gente.

**[05:03]** E um ponto importante também dizer, galera, que a maior parte desses sistemas de arquivo, no final das contas, são complementos um dos outros, né? Um eu preciso gravar e ter acesso rápido, outro eu preciso ter mais acessos a informações dos processos, também isolamento, entender todos esses processos como eles trabalham. Eu quero também ter acesso mais a dispositivos de uma forma estruturada, que é no caso do SIS o MQ, eu trabalho com essa comunicação entre processos então essa parada é importante agora, um outro ponto também que é importante, que é o cara que a gente chama aí de, nesse caso, debug FS ele já é algo mais técnico inclusive, opa mais técnico, inclusive, opa, mais técnico, inclusive, principalmente para a gente debugar, vamos dizer, o que está acontecendo ali no kernel, tá?

**[05:53]** Então, o Debug.fs, ele é um sistema de arquivos usado para depuração ou debug no kernel, ele pode ser montado no barra sys, barra kernel, barra debug, e ele fornece informações detalhadas que ajudam a depurar problemas no kernel e no sistema como um todo, tá? Então, esse cara, ele é muito mais hard. Normalmente, toda vez que você é desenvolvedor, quer ter acesso a informações mais abaixo nível, você pode ter acesso a esse cara aí, tá? Então, é muito comum você ver. Agora, olha só que interessante, ele traz outras informações complementares que não estão no proxy e não estão apenas no barra SIS, tá? Olha só que interessante, ele é um cara mais especializado, não que através dele você não consiga ter essas outras informações, mas ele é um cara muito mais especializado, então ele traz ali e ele acaba gerando toda essa complementação.

**[06:53]** Galera, tudo que você pode ver, que a gente focou e que a gente foca aqui nesse curso, é conseguir trazer uma visão mais clara sobre o containers, obviamente se eu quisesse de forma geral, eu poderia meio que ter pulado essa parte de sistema de arquivos porque acaba caindo num nível mais técnico, mais baixo ainda, e ele não serve necessariamente pra containers mas ele serve também para o sistema operacional como um todo. Mas eu acho que o grande ponto aqui que eu queria fazer especificamente era mostrar como que um container que roda de forma isolada consegue ter acesso a informações do sistema operacional para ele conseguir trabalhar.

**[07:45]** Então, essas montagens que acontecem em tempo de execução, elas são extremamente necessárias quando a gente quer rodar aplicações, sistemas, trabalham com dependências, né? A gente deu o exemplo do Alpine e coisas desse tipo, tá? Próximos vídeos, a gente vai fazer um resumão de tudo que a gente viu. Espero que você esteja curtindo até agora tudo que foi mostrado novamente é uma ideia muito mais, não digo abstrata né, mas uma ideia muito mais especializada pra você conseguir sacar um pouco mais por trás dos mundos dos containers

---

← [Entendendo tmpfs e procfs](../m04-sistemas-de-arquivos/f404-m04-a02-entendendo-tmpfs-e-procfs.md) · [Mais sobre sistema de arquivos](../m04-sistemas-de-arquivos/f404-m04-a04-mais-sobre-sistema-de-arquivos.md) →
