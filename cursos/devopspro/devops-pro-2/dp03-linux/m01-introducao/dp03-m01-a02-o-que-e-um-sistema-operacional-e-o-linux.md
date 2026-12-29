---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Linux"
modulo: "Introdução"
aula: 2
titulo: "O que é um sistema operacional e o Linux ?"
duracao: "06:39"
status: transcrita
conteudo_id: 11
video_id: "3643cc96-d3f7-4632-a22b-9b75da0176aa"
temas: []
---

# O que é um sistema operacional e o Linux ?

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Linux](../dp03-linux.md) › [Introdução](dp03-m01-introducao.md)

← [Importância de se aprender Linux no mercado de hoje](../m01-introducao/dp03-m01-a01-importancia-de-se-aprender-linux-no-mercado-de.md) · [Como é o sistema de arquivos no Linux](../m01-introducao/dp03-m01-a03-como-e-o-sistema-de-arquivos-no-linux.md) →

## Transcrição

**[00:00]** Bom, mas antes da gente falar sobre Linux, eu quero voltar um pouquinho e falar sobre sistemas operacionais. Quando nós trabalhamos com computação, temos dois elementos distintos. Temos o hardware, que são os elementos físicos, processador, memória, disco rígido, periféricos, enfim. Tudo que é palpável, tudo que é físico, está ali no hardware. E as unidades lógicas, ou melhor, os elementos lógicos da computação, que são os softwares, são os programas que eu instalo na minha máquina e que eu vou diretamente interagir com eles. Então, Google Chrome, VS Code, Postgre, Nginx ou qualquer software escrito em linguagens de programação como Python, .NET e Java são softwares.

**[00:50]** É muito comum a gente ver aí que a galera fala que o hardware é o que a gente chuta e o software é o que a gente xinga. Então, em computação eu tenho hardware e software. E todo software vai interagir com o hardware ele precisa dos recursos do hardware para poder funcionar então o Google Chrome vai consumir ali processador memória o VSCode também e todo esse consumo sem algo gerenciando ali sendo intermediário esses programas podem gerar, porque eu posso ter ali o Google Chrome consumindo o recurso que já está sendo consumido pelo VSCode ou ter alguma limitação de recurso que o software precisa ter e nada vai gerenciar isso seria uma bagunça da porra então pra fazer esse intermédio entre os programas e o hardware, eu tenho o sistema operacional.

**[01:51]** Então, qualquer chamada a recursos de hardware pelos softwares é feita pelo sistema operacional. Na verdade, ele faz para o sistema operacional e o sistema operacional é que vai gerenciar isso. O sistema operacional é formado por alguns elementos. Ele é formado pelo kernel, que é justamente o elemento base do sistema operacional. É ele que tem as bibliotecas de interação com o hardware. Eu tenho bibliotecas em geral e aplicativos. São minhas aplicações, meus softwares instalados. Tudo isso que vai fazer com que eu interaja com o sistema operacional. Então, eu tenho o kernel que vai fazer todo o gerenciamento do hardware e interfaciar com os softwares. Eu tenho softwares já no meu sistema operacional, um gerenciador de janela, eu tenho interface gráfica para que o usuário consiga interagir, eu tenho ferramentas de linha de comando para interagir digitando linha de comando e tem algumas bibliotecas também para que os meus softwares interajam com o kernel, interajam com o meu hardware, com os meus softwares interagem com o kernel, interagem com o meu hardware, com os meus elementos físicos. Então isso forma o sistema operacional.

**[03:12]** Eu tenho basicamente aí três sistemas operacionais muito famosos. A gente fala mais em computação, tem também os de celular, mas aqui vou focar só nos de computador e desktop, que é o Windows, o Linux e o Mac. Aqui o foco é no Linux. O Linux foi criado em 1991 por Linus Torvalds. Ele é um projeto inspirado no Minix, que é um outro sistema operacional baseado em um outro sistema chamado Unix e ele é um projeto open source 100%, ou seja, ele tem um código aberto, você pode utilizar sem problema nenhum e você pode inclusive distribuir ele gratuitamente, você pode usar tanto em desktop quanto servidores é o principal sistema operacional quando a gente fala de cloud, quando a gente fala de cloud computing boa parte das tecnologias são baseadas em Linux e o Linux também é a premissa base para se trabalhar com containers, mas eu falei também que o sistema operacional é formado de kernel, aplicativos e bibliotecas o Linux é o kernel, ele é aquele núcleo, a base do sistema operacional e os aplicativos e bibliotecas você pode colocar o que você bem entender você pode utilizar gerenciadores de janela diferentes, pode utilizar KDEG, tem várias ferramentas para gerenciamento de janela com Linux e outros pacotes que podem vir junto do sistema

**[04:53]** operacional. E isso forma todos esses pacotes que são inseridos ali junto com o kernel Linux, forma a distribuição Linux. Então, você tem aí no mercado várias distribuições como Debian, Red Hat, SUSE, que são as mais famosas, mas você também tem aí os derivados dessas distribuições, que é o Ubuntu, o Fedora, você tem o Pop!OS, que é um cara que eu utilizo muito aqui, o meu sistema operacional, o meu Linux, que eu utilizo no meu meu notebook é o Pop!OS que ele é a mais amigável aí para o usuário e cada distribuição ela é criada com uma premissa o Debian é muito utilizado para servidores Red Hat também tem uma ele tem um Red Hat Enterprise para soluções de servidores, o SUSE também tem lá o SUSE Enterprise e o OpenSUSE, Enterprise para servidores e o OpenSUSE é uma versão aberta, onde você consegue utilizar no seu desktop, o Fedora também é utilizado bastante em desktop, então você tem aí distribuições Linux focadas em objetivos diferentes.

**[06:05]** Então você pode ter uma distribuição Linux utilizando no servidor e uma outra distribuição Linux utilizando no seu desktop. Como eu falei, no meu exemplo aqui eu tenho um Pop!OS, ele é muito utilizado para desktop e ele é baseado no Ubuntu, que também é baseado no Debian. Então você tem aí distribuições que são sempre muito derivadas. Bom, então agora que você sabe o que é o Linux, o que é um sistema operacional e como é uma distribuição Linux, vamos entender agora as particularidades do Linux.

---

← [Importância de se aprender Linux no mercado de hoje](../m01-introducao/dp03-m01-a01-importancia-de-se-aprender-linux-no-mercado-de.md) · [Como é o sistema de arquivos no Linux](../m01-introducao/dp03-m01-a03-como-e-o-sistema-de-arquivos-no-linux.md) →
