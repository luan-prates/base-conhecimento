---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Começando do zero"
aula: 2
titulo: "Instalando Docker"
duracao: "05:45"
status: transcrita
conteudo_id: 6712
video_id: "4cbaf8fb-17f5-4c6f-993e-99f8d2fb2e3f"
temas: []
---

# Instalando Docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Começando do zero](f302-m01-comecando-do-zero.md)

← [Introdução](../m01-comecando-do-zero/f302-m01-a01-introducao.md) · [Conhecendo o WSL 2](../m01-comecando-do-zero/f302-m01-a03-conhecendo-o-wsl-2.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora eu quero falar rapidamente pra você em relação à parte da instalação do Docker. Eu gostaria muito que você prestasse atenção nesse momento porque a parada é o seguinte pessoal, o Docker ele é um projeto pra rodar no Linux, ponto, acabou. Então se você quiser ter a melhor performance do mundo e trabalhar com o Docker, com os recursos nativos, com todos os recursos que ele tem, o Docker é um sistema, é um camarada que foi feito pra rodar no Linux. Isso é incontestável, é um fato e ponto. Porém, obviamente, a gente quer poder rodar o Docker em outros ambientes. Por exemplo, eu utilizo o Mac e no Mac, como que eu faria pra trabalhar com o Docker no Mac? E quem utiliza o Windows, como é que trabalharia com o Docker no Windows? Então eu quero falar rapidamente um pouco essa história pra você e daí já deixar livre pra que você consiga instalar o Docker na sua máquina de acordo com o seu ambiente.

**[01:07]** Mas o ponto é o seguinte pessoal, tanto no Mac quanto no Windows, quando você vai utilizar, você tem um camarada que a gente chama de Docker Desktop. Então tá vendo aqui, Docker Desktop. Esse Docker Desktop, no final das contas, ele funciona da seguinte forma, ele é um Docker, entre aspas, visual, que você consegue configurar algumas coisas pra rodar ali na sua máquina. E ele tem uma versão, inclusive pra Mac, e versões aqui pra rodar no Windows. Mas o grande ponto é o seguinte, nesse caso ele nunca vai rodar nativamente como se ele estivesse rodando no Windows, no Linux. Então por exemplo, quando eu estou trabalhando com o Docker aqui pro Mac, ele roda muito bem, ele é performático e tudo mais, mas não é como se fosse no Linux.

**[02:02]** Então o que ele faz internamente? Ele gera uma pseudo máquina virtual e essa pseudo máquina virtual ela é Linux, então todos os comandos que eu estou rodando no Docker, ele está rodando nessa máquina virtual para que eu consiga ter os recursos do Docker. Então no final das contas, o meu próprio Docker Desktop aqui no Mac, ele está sendo executado contra uma máquina virtual Linux que está sendo rodada aqui pra mim. Obviamente que esse approach de como que o Docker está sendo executado e tudo mais, ele pode sofrer mudanças conforme o tempo e etc. No Windows é a mesma coisa, mas o Windows ele tem algo que é muito, mas muito importante e eu mais o que recomendo que você faça isso, é você trabalhar com o WSL. O que é o WSL no final das contas? É você trabalhando como Linux, como um subsistema do Windows.

**[03:00]** Então basicamente você vai ter um Linux instalado dentro do seu Windows, mas ele não é uma máquina virtual, então você vai ter acesso a todos os recursos que você precisa do Docker, como fazer isso. Como que eu instalo o WSL e rodo o Docker e pego todas as manhas para você não se perder no seu dia a dia? Eu vou pedir para o Luiz Carlos, ele trabalha com o Windows e ele vai gravar, ele está deixando gravado aí pra você passo a passo e todas as dicas básicas e necessárias para você rodar o WSL e rodando o Docker na sua máquina Windows, caso você esteja trabalhando com o Windows. Agora vai uma dica aqui galera, não desista! Tente organizar o seu ambiente da melhor forma possível, nem que você gaste um tempinho a mais no começo.

**[03:55]** Esse tempo ele vai se pagar lá na frente, porque eventualmente, sei lá, você instala de qualquer jeito, não usa WSL e tudo mais, o que vai acontecer? Lá pra frente você vai precisar, sei lá, compartilhar um volume Docker em uma NodeModules, por exemplo, onde tem um trilhão de arquivos, pode ficar lento no seu computador. Então segue as dicas aí do Luiz, caso você esteja utilizando o Windows, utilizando o WSL. Se você estiver trabalhando com Mac, chega e baixa aqui o Docker Desktop, na minha máquina está funcionando bom, não tenho muito de que reclamar. E se você está utilizando o Linux, aí você vai instalar daquela melhor forma possível, a PT-GET INSTALL, no caso de Ubuntu, Debian, Like, etc.

**[04:46]** E se você estiver utilizando Fedora, Like, Red Hat, etc. Você vai utilizar o IUN para instalar o Docker, não tem muito segredo aí nesses casos, para a parte do Linux, no final das contas é o mais tranquilo você realmente fazer a instalação. Então esse aqui é o site do Docker, você pode instalar o Docker Desktop, e segue abaixo, segue o fio aí, caso você esteja utilizando o Windows, eu super recomendo que você veja os tutoriais abaixo, inclusive eles têm até umas dicas, acho que de backup, etc, para você ficar tranquilo quando você for trabalhar com o Windows. Beleza? Então segue firme, deixa o Docker redondinho, para a gente começar essa jornada de uma forma bem tranquila. Um grande abraço e vamos que vamos!

---

← [Introdução](../m01-comecando-do-zero/f302-m01-a01-introducao.md) · [Conhecendo o WSL 2](../m01-comecando-do-zero/f302-m01-a03-conhecendo-o-wsl-2.md) →
