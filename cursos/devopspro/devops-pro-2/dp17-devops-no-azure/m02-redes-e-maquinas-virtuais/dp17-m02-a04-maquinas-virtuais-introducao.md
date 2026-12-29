---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Redes e Máquinas Virtuais"
aula: 4
titulo: "Máquinas Virtuais - Introdução"
duracao: "06:19"
status: transcrita
conteudo_id: 1116
video_id: "a3c3bfdc-d9dc-470f-8e55-76b24225f981"
temas: []
---

# Máquinas Virtuais - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Redes e Máquinas Virtuais](dp17-m02-redes-e-maquinas-virtuais.md)

← [Rede e VNet - Prática](../m02-redes-e-maquinas-virtuais/dp17-m02-a03-rede-e-vnet-pratica.md) · [Máquinas Virtuais - Prática](../m02-redes-e-maquinas-virtuais/dp17-m02-a05-maquinas-virtuais-pratica.md) →

## Conteúdo

##### Tamanhos das máquinas virtuais

[https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/overview](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/overview)

## Transcrição

**[00:00]** Bom, então agora vamos falar aqui sobre o principal serviço computacional do Azure. E não só do Azure, mas dos outros cloud providers também, que é a máquina virtual. Nada mais é do que uma máquina virtual, bem parecida com o modelo on-premise. Inclusive, esse serviço é o mais próximo do modelo de data center. Ele entra na categoria de serviço IAGE, Infrastructure as a Service. Nada mais é do que uma máquina virtual. E para você criar a sua máquina virtual, você precisa definir alguns elementos. Primeiro, você precisa definir o perfil computacional. Quanto de CPU, quanto de memória, qual é o seu perfil de hardware dessa máquina virtual? Eu já vou mostrar aqui uma lista onde você consegue ver mais detalhes sobre esses perfis e eu vou mostrar também uma linha de comando para você listar os perfis.

**[00:53]** Outro ponto importante, você precisa ter uma Network Interface, uma interface de rede, que é a placa de rede espetada na sua máquina virtual que vai se comunicar com a sua rede. Então você vai ter a máquina virtual vinculada à subnet, fazendo a comunicação pelo network interface. Outros dois pontos importantes também é quanto de disco que essa máquina vai ter. Então você vai definir isso na hora que você cria a sua máquina. E também a imagem do sistema operacional. Qual o sistema operacional que você vai rodar? Você pode ter uma máquina virtual com Linux, com Windows, com Mac, não importa. Você pode escolher a imagem que você vai utilizar. Então, definido esses elementos, é só você criar a sua máquina virtual.

**[01:41]** Como eu disse, você hoje no Azure e nas outras cloud providers também, você tem inúmeros perfis computacionais que você pode utilizar. E aí cada um desses perfis vai atender uma necessidade específica. Então, eu vou pegar aqui o link e vou abrir aqui para mostrar para você. Deixa eu compartilhar aqui a minha tela. Você pode definir aqui o você vai ter aqui na documentação os sizes e as séries e o nome de série dessas desses perfis de máquina virtual aqui embaixo você tem o tipo a série e o tamanho a série é separado aqui por essa nomenclatura aqui onde ele fala sobre família sobre famíliafamília, o recurso, certo? Então, é legal dar uma olhada nessa documentação, vai ficar o link aí embaixo, mas, basicamente, você tem aqui, ó, as máquinas pra uso geral, que tem aqui a família A, a família B, a família D, e aí aqui, ó, ele explica cada um desse, cada uma dessas características de família.

**[02:48]** Você tem também aqui para computação otimizada, ou seja, você vai ter um uso maior de CPU. Você vai ter uma performance maior em CPU. Então, aplicações que consomem mais CPU faz sentido você utilizar essa computação otimizada. Você vai ter aqui memória otimizada, quando você tem uma aplicação que utiliza mais memória. E também tem aqui para storage otimizado, quando você precisa ter otimização no seu disco, onde você vai armazenar um volume alto de informações e você precisa ter um maior alto né você precisa ter uma taxa de transferência com o seu disco maior porque você vai consumir muita informação inclusive ele falou aqui ó sobre Big Data SQL no SQL é banco de dados no SQL faz sentido você utilizar esse tipo aqui de perfil computacional e E a gente tem aqui também os de GPU, onde você vai utilizar aqui muito o processamento de vídeo, de GPU, processamento gráfico.

**[03:54]** Então, por exemplo, aplicações que trabalham com machine learning, inteligência artificial, você vai utilizar mais esse cara. E tem aqui também outros perfis, por isso que vale muito a pena você dar uma olhada aqui nessa documentação para você entender melhor. E aí, você vai definir aqui qual o perfil computacional que você vai utilizar e vai definir ali na hora de criar a sua VM, a sua máquina virtual. Para você listar aqui esses perfis de uma forma mais rápida, você tem aqui esse comando que é o az vm list sizes. E aí você pode colocar aqui a localização, porque sim, a localização faz diferença. Se você definir ali em qual localização você vai utilizar, você vai ter perfis ali diferentes, perfis disponíveis e perfis que podem não estar disponíveis então aqui no caso eu vou botar o ist o s e vou colocar aqui o output como é o output aqui como table executo aqui e aí ele vai mostrar aqui para mim os perfis que eu tenho disponíveis.

**[05:05]** Deixa eu diminuir aqui um pouquinho. Melhor assim, né? Botar aqui assim vai ser melhor. Deixa eu dar um clear aqui e colocar aqui novamente. Então aqui ele vai mostrar os perfis que eu tenho disponíveis. E aí ele... Deixa eu até diminuir aqui um pouco mais. Aqui, beleza. E aí você consegue eu até diminuir aqui um pouco mais. Aqui, beleza. E aí você consegue enxergar aqui as informações. O máximo de disco que ele trabalha, quantidade de memória, o nome, número de cores, de CPU, o tamanho aqui do disco do sistema operacional e por aí vai. Então aqui você consegue listar todos eles, beleza? Então, de novo, recomendo que você veja essa documentação que eu vou deixar aí embaixo para você entrar mais no detalhe e entender as famílias que tem disponível no Azure.

**[05:57]** E é importante que essas famílias vão alterando, os perfis computacionais vão alterando. Então, sempre verifique aí as novidades as mudanças para você ficar por dentro de do que que você tem disponível então agora que você já entendeu aqui como funciona a máquina virtual vamos criar ela aqui no nosso

---

← [Rede e VNet - Prática](../m02-redes-e-maquinas-virtuais/dp17-m02-a03-rede-e-vnet-pratica.md) · [Máquinas Virtuais - Prática](../m02-redes-e-maquinas-virtuais/dp17-m02-a05-maquinas-virtuais-pratica.md) →
