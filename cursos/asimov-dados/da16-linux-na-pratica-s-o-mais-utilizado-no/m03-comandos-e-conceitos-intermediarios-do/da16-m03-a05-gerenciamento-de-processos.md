---
tipo: aula
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Comandos e Conceitos Intermediários do Linux"
aula: 5
titulo: "Gerenciamento de Processos"
duracao: "08:44"
status: transcrita
conteudo_id: 64647
video_id: "ef74f7e5-235d-4e26-9c26-b150529d0bba"
temas: []
---

# Gerenciamento de Processos

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Comandos e Conceitos Intermediários do Linux](da16-m03-comandos-e-conceitos-intermediarios-do.md)

← [Comandos CHOWN e CHMOD](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a04-comandos-chown-e-chmod.md) · [Gerenciamento de Usuários e Grupos no Linux](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a06-gerenciamento-de-usuarios-e-grupos-no-linux.md) →

Material: <https://drive.google.com/file/d/1j1cRAANKIgCWvW2KLccGKiALSt9AgAYG/view?usp=sharing>

## Transcrição

**[00:00]** Olá, bem-vindos novamente a nossa aula de Linux e agora vamos ver como controlar processos, como controlar programas que estão rodando na sua máquina virtual, na sua máquina virtual Linux. Então é o seguinte, muitas vezes você tem algum programa que está rodando na sua máquina e ele pode estar consumindo muitos recursos e existe a necessidade de você finalizar esse programa. Tem programas que são gráficos, você vai lá e fecha a janela e tem programas que não são gráficos. Então, tem maneiras e maneiras de você finalizar o programa. Às vezes um programa gráfico ele trava. Acontece com qualquer sistema operacional, tem algum erro no programa, algum bug e ele dá uma travada. E às vezes não responde nem ao fechar a janela. Então você tem que às vezes exterminar, matar o programa, ou seja, você vai forçar um fechamento.

**[00:45]** Lá no Windows, se eu não me engano, você aperta Ctrl Alt Del e escolhe o processo e manda finalizar. Só que aqui no Linux você faz isso muitas vezes pela linha de comando. Então vamos fazer isso, vamos simular esse cenário. Primeiro, como é que você lista os processos que estão rodando? Primeiro programa que a gente vai usar, primeiro comando é o comando ps. Se você colocar só ps, ele vai listar só os programas que estão executando nesse terminal. Por exemplo, o próprio comando ps, que eu acabei de executar, e o bash. Então nesse terminal estão executando só esses programas. Mas se você quiser saber, por exemplo, todos os programas que estão rodando, você pode botar, por exemplo, o parâmetro aux. Tem outros parâmetros que você pode botar também. Eu tenho vários exemplos disso na nossa postila.

**[01:34]** Mas se você botar o aux, ele acaba listando um monte de programas que estão sendo executados na sua máquina. A primeira coluna diz o usuário que criou esse processo. A segunda coluna seria o número do processo. Isso é importante para poder derrubar o processo, para matá-lo. A terceira coluna diz quanto de CPU ele está usando. Mas ele está usando tão pouco CPU naquele momento que parece que é 0%, mas ele está usando sim a CPU. Aqui é a quantidade de memória percentual. E o mais importante aqui é a linha de comando, o comando que foi utilizado. Mas como seria um exemplo prático para poder matar um processo que esteja executando? Vamos lá. Vamos fazer o seguinte. Eu vou executar um editor de texto chamado FeederPad.

**[02:20]** Está aqui o FeederPad executando. Vamos supor que o FeederPad, por alguma razão, esteja travado. Então eu tento apertar aqui o botão fechar e ele não fecha. Então como é que eu faria para ver esse FeederPad e matá-lo? Vamos tentar com o comando ps e ver se ele me ajuda. Então ps somente não dá, porque ele não está mostrando o comando FeederPad executando. Está mostrando só o que está executando no terminal. Se eu botar aux e procurar alguma coisa relacionada ao FeederPad, aparece aqui o Feeder executado por Daniel e o número do processo é esse. Então como é que eu vou matar esse processo? Eu pego o número do processo 14686, lembre-se, ele está aberto aqui. E eu vou usar o comando kill, kill 14686.

**[03:10]** E o processo morre, sumiu a janela. Vou executar de novo para a gente fazer de uma maneira diferente. Vamos supor que eu estou com aquela preguiça de querer saber o ID do processo. E eu sei que só tem esse FeederPad aberto, só tem esse aberto, só esse que eu me importo. Eu tenho um comando que é uma variação do kill, que é o killall, killall. E em vez de eu passar o número do processo, eu vou passar um nome. Vou botar aqui FeederPad. E ele acaba matando o programa, porque o nome do programa é FeederPad. Se eu executar ele aqui pela linha de comando, ele aparece também. Então, se eu botar killall e o nome do processo, ele mata, mas ele vai matar todos os processos que tenham esse nome, FeederPad. Se eu tiver dois abertos, ele vai matar todos. Mas se eu quiser matar especificamente um processo, eu pego pelo número do processo.

**[03:59]** Só que o comando ps, às vezes, ele é um pouco chato de você trabalhar. Então, tem outras maneiras de trabalhar. Tem o comando top, que ele mostra todos os programas que estão rodando aqui na tua máquina. Eu vou executar de novo o FeederPad, que é o nosso cobaia. E ele deve aparecer em algum momento aqui. Está aqui, FeederPad. E o processo dele mudou. O ruim é que ele muda de lugar. Às vezes, é 14, 717. Eu não gosto de trabalhar com top. Ele não é muito intuitivo. Mas tem como você, por exemplo, ordenar os processos por uso de CPU, que é com shift p. Então, os que estão usando mais CPU vão aparecer primeiro. Então, às vezes, quando um programa trava, ele usa muita CPU, usa muita memória.

**[04:47]** Se eu botar shift m, ele vai botar pelo uso de memória. E acabou aparecendo o nosso FeederPad, que é 14, 722. Então, vamos tentar matar esse cara, que ele está aqui. Eu vou matar agora ele, o Kill. 14, 722. E foi-se embora o FeederPad, a nossa vítima. Novamente, vamos botar aqui o FeederPad executando. Só que eu vou usar um comando agora para verificar o processo um pouco diferente, que é o htop. O htop é muito melhor que o top, porque ele é muito mais intuitivo. Olha, ele está mostrando aqui os cores que tem usados na máquina virtual. São quatro cores, quase não estão sendo utilizados. Aqui é a quantidade de memória utilizada, que é 478 de aproximadamente 2 GB. E o swap, que é o disco de troca.

**[05:33]** Quando a memória começa a acabar, ele começa a usar o HD como se fosse memória. Então, é o arquivo de troca ou o disco de troca. No caso dessa distribuição Linux, ele está usando um arquivo de troca. Aqui o tanto de tasks que tem, o uso médio do sistema, e há quanto tempo o sistema está ligado. Show de bola. Aqui está o número do processo, usuário, e aqui os processos. Mas eu posso fazer um filtro. Eu posso filtrar e botar aqui Feeder. Começar a colocar, se eu colocar certo. Se eu colocar errado, não aparece. Feed, vou botar aqui Clear. Vou fazer filtrar de novo, botar Feeder. Ele apareceu o Feeder Pad. Às vezes um processo, um programa, quando ele inicia, ele cria mais de um processo. Às vezes ele cria um processo para ler a entrada, outro processo para se comunicar em rede, por aí vai.

**[06:23]** Por exemplo, se a gente iniciar o Firefox aqui, ele cria dezenas de processos. Então, eu vou pegar um processo aqui, que é esse daqui, e matá-lo. Em vez de eu ir lá para o Kill, eu posso matá-lo aqui dentro do Htop. Selecionei e vou apertar aqui, clicando com o mouse, o mesmo Kill, e vai sumir aqui, ele está mandando o sinal e vai sumir aqui o Feeder Pad. Assim, eu tenho que escolher o sinal, Send Signal. Eu vou mandar o Seek Kill para ele matar. Send, aí matou o processo. Você pode mandar até o tipo de sinal, porque com o comando Kill, também você pode mandar um sinal diferente. Mas, normalmente, o sinal padrão pode funcionar. Um sinal que, às vezes, é necessário é o "-9", que é o Seek Kill, exatamente. Que é você fazer Kill, "-9", e o número do processo.

**[07:12]** Quando você dá só Kill, dá para o programa finalizar com, digamos assim, com tranquilidade, com graça. Então, seria assim, eu dou tempo do programa salvar alguma coisa, ele mesmo, se ele quiser salvar alguma coisa. Quando eu dou o "-9", já não termina com tanta graça. Ele detona e finaliza o processo, não quer nem saber. Se o processo tem que se finalizar salvando configurações, ou coisa desse tipo. Ou salvando o cache, ou coisa desse tipo. Ele simplesmente acaba com o programa. Então, o que a gente viu nessa aula? Como listar processos usando o comando PS. Como matar processos usando o Kill. E também Kill, "-9", que você mata forçando o processo a finalizar.

**[07:58]** Como listar processos usando o Top também, e o Htop. Eu prefiro, sinceramente, usar o Htop na maior parte das vezes, porque ele é mais intuitivo. Você pode ordenar processo, por memória, por CPU, simplesmente clicando no local certo. Pode matar processos, fazer filtro, de acordo com o nome que você espera naquele processo. No caso, por exemplo, se você quiser matar o Firefox, você botaria no filtro Firefox, apareciam todos os processos do Firefox, você poderia matar todos de uma vez. Então, o Htop é o melhor que tem para controle de processos. É o que eu utilizo no meu dia a dia. Então, nessa aula você viu como gerenciar processos. E na próxima aula a gente vai ver como gerenciar usuários. Então, a gente vai poder adicionar e remover usuários. Então, até a próxima aula.

---

← [Comandos CHOWN e CHMOD](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a04-comandos-chown-e-chmod.md) · [Gerenciamento de Usuários e Grupos no Linux](../m03-comandos-e-conceitos-intermediarios-do/da16-m03-a06-gerenciamento-de-usuarios-e-grupos-no-linux.md) →
