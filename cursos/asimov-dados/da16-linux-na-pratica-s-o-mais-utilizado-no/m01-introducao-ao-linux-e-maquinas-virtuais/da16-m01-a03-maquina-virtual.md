---
tipo: aula
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Introdução ao Linux e Máquinas Virtuais"
aula: 3
titulo: "Máquina Virtual"
duracao: "07:19"
status: transcrita
conteudo_id: 64632
video_id: "f5207d66-8fbd-4436-98d0-da8cab69e3c4"
temas: []
---

# Máquina Virtual

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Introdução ao Linux e Máquinas Virtuais](da16-m01-introducao-ao-linux-e-maquinas-virtuais.md)

← [O que é o Linux?](../m01-introducao-ao-linux-e-maquinas-virtuais/da16-m01-a02-o-que-e-o-linux.md) · [Instalação do VirtualBox](../m01-introducao-ao-linux-e-maquinas-virtuais/da16-m01-a04-instalacao-do-virtualbox.md) →

Material: <https://drive.google.com/file/d/1j1cRAANKIgCWvW2KLccGKiALSt9AgAYG/view?usp=sharing>

## Transcrição

**[00:00]** Olá, muito bem-vindos ao nosso curso de Linux e comprometido, vamos ver agora o que é esse negócio de máquina virtual. Olha, o nosso objetivo é instalar um Linux, tá? Primeiro precisa instalar para poder utilizar o Linux e nós temos as seguintes opções. Nós podemos fazer o tal do dual boot, que você tem um Windows separado do Linux, ou seja, o dual boot é no processo de boot, o processo de inicialização da sua máquina, então, você ligou a sua máquina, você vai escolher entre o Windows ou o Linux, ou seja, você vai poder usar um de cada vez, no caso, se você tiver um computador com o Windows instalado, né? Aí você vai ter que instalar o Linux e ele vai ter que ter uma parte do disco para o Windows e uma parte do disco para o Linux e totalmente separado, então você perde muito em flexibilidade, por quê?

**[00:49]** Porque você vai ter que desligar o Windows para poder utilizar o Linux e isso fica um pouco inviável, porque às vezes os seus arquivos e coisas que você precisa transferir para o Linux estão no Windows, tá? Então, dual boot geralmente não é uma boa opção, tá? A única vantagem do dual boot é que você consegue a melhor performance possível, porque só tem um sistema rodando de cada vez, tá? Essa é a grande vantagem. A outra opção é a máquina virtual, que eu estou representando aqui pelo símbolo do VirtualBox, que é o software de máquina virtual que a gente vai utilizar ao longo do curso, tá? E a máquina virtual é muito mais interessante, porque você pode estar no seu sistema Windows ou um sistema Mac e você instala o VirtualBox e através do VirtualBox você consegue rodar o Windows e o Linux ao mesmo tempo, de forma que o Windows fica isolado do Linux e as mudanças que eu fizer no Linux não tem possibilidade de afetar o Windows, tá? Então, você pode fazer uma instalação do Linux sem alterar o seu sistema principal, que é o Windows, né?

**[01:53]** Ou, então, pode ser o MacOS, no caso, quem tem um computador Mac. Aí, a terceira opção é o WSL. O WSL é um sistema de virtualização, assim como o VirtualBox, só que ele é um sistema que integra mais o Windows e o Linux, tá? Roda os dois ao mesmo tempo, só que ele tem várias limitações, tá? Comparado com o VirtualBox. As que me incomodam mais é a questão de eu não poder executar aplicativos gráficos, então, se eu quiser ver um aplicativo gráfico no WSL, eu posso até conseguir executar, mas não é tão fluido como eu tivesse ele instalado no VirtualBox. Não é fluido, você... parece uma coisa extraterrestre, sabe? Você tá fazendo uma coisa que você nem faz no Windows, normalmente, e nem faz no Linux, normalmente. Você faz no WSL.

**[02:44]** E o segundo ponto, que é muito mais forte, é que ele é um produto Microsoft, então, é só pra quem tem o Windows. Então, por exemplo, se você migrar e comprar uma máquina Mac, né? Você não vai conseguir rodar o WSL, então, o VirtualBox, ele ganha nisso, né? A máquina virtual, o VirtualBox ganha nisso que ela funciona tanto no próprio Linux, eu posso ter máquinas virtuais criadas no Linux, eu posso ter máquinas virtuais criadas no Windows e eu posso ter máquinas virtuais criadas no MacOS. Então, ele é bastante eclético, tá? E o que é essa tal de máquina virtual? Vamos tentar quebrar esse conceito de uma forma bem simplificada. A máquina virtual, ela funciona da seguinte forma. Vamos supor que você tem um servidor. O servidor é uma máquina, né? É uma máquina. Você tá lá com a sua máquina e, em cima do servidor, você tem o seu sistema operacional.

**[03:34]** O sistema operacional que você usa no seu dia-a-dia pode ser o Windows, por exemplo. E aí, você instala um software de virtualização, que a gente chama de hipervisor aqui. Você tem opções. Tem o QEMU, que às vezes chamam de QEMU, o Oracle VirtualBox e o VMware, tá? Aí, depois eu vou falar dessas opções bem direitinho, mas vamos continuar aqui. O hipervisor serve pra quê? Pra fazer essa camada de abstração que você pode instalar outros sistemas operacionais, que vão rodar em cima do sistema operacional que você já tem instalado. Então, cada coluna dessa que tem app, aplicativos, bibliotecas e o sistema operacional convidado, que é o Guest SO, cada coluna dessa pode ser um sistema operacional diferente. Então, eu poderia, por exemplo, com o mesmo hipervisor rodando em cima do Windows, ter o Linux instalado, ter um MS-DOS, que é um sistema antigo, ou um outro sistema operacional qualquer que exista aí. Não sei, um outro sistema operacional, tá?

**[04:36]** Posso ter um outro sistema operacional. Então, posso ter três sistemas operacionais rodando em cima do sistema operacional Windows, tá? Então, isso dá bastante flexibilidade. E essa camada do hipervisor, ela isola esses sistemas operacionais convidados do sistema operacional Host, que é o sistema operacional principal, que está hospedando esses outros sistemas operacionais Guest. Aí você tem hipervisores diferentes, né? Tem o VirtualBox, o QEMU e o VMware. O VMware, ele é proprietário. Ele tem a versão gratuita. Se eu não me engano, parte do VMware, ou ele todo agora, parece que é código aberto. Eu não tenho certeza, tá? Mas eu tenho certeza que ele é gratuito. Tem a parte gratuita dele, mas também tem a paga, se você quiser pagar. E isso acaba dificultando um pouco, né? Porque nem todo mundo vai ter capacidade, talvez, de pagar pelo VMware.

**[05:29]** O QEMU é muito bom, tá? Ele é muito rápido, é um sistema muito legal, só que ele é mais difícil de configurar. Eu, às vezes, uso o QEMU quando eu estou precisando de uma performance que é muito difícil de conseguir, mas também eu passo horas lendo o manual para conseguir essa performance. Então, tem uma troca. Eu consigo um pouco mais de performance no QEMU, só que eu passo horas lendo o terminal para instalar uma máquina virtual com o máximo de performance possível. Já o VirtualBox, ele é muito legal porque ele é código aberto, então você pode instalar na sua máquina tranquilamente. Inclusive, ele tem uma cópia nos repositórios do Linux, então você pode usar um gerenciador de pacotes para você instalar no Linux, por exemplo. E você pode instalar no seu Windows, baixando o site deles. E ele é muito fácil de usar, tá? Ele é muito, muito fácil.

**[06:18]** É feito pela Oracle, que é uma empresa, mas é de código aberto e ele é muito tranquilo de usar. Então, é o que a gente vai usar aqui. Então, o que a gente conclui aqui da aula? O que é a máquina virtual? É a maneira de eu ter uma virtualização do meu sistema operacional que vai rodar em cima desse tal de hipervisor, que é um software que eu utilizo para fazer essa simulação, digamos assim, de um sistema operacional em cima do outro, tá? E esse hipervisor que a gente vai usar vai ser o VirtualBox. E esse VirtualBox aqui é gratuito e é código aberto e ele é bem rápido. Raramente eu consigo ver um exemplo que eu preciso, por exemplo, do QEMU e passar uma hora lendo manuais, em vez de instalar o Linux em, sei lá, 3 ou 4 minutos.

**[07:05]** Então, a gente vai usar isso daí e nas próximas aulas você vai ver como instalar o Linux, como usar a linha de comando, como usar aplicativos gráficos e tudo mais que ele tem a fornecer para a gente. E até a próxima aula, então. Tchau, tchau!

---

← [O que é o Linux?](../m01-introducao-ao-linux-e-maquinas-virtuais/da16-m01-a02-o-que-e-o-linux.md) · [Instalação do VirtualBox](../m01-introducao-ao-linux-e-maquinas-virtuais/da16-m01-a04-instalacao-do-virtualbox.md) →
