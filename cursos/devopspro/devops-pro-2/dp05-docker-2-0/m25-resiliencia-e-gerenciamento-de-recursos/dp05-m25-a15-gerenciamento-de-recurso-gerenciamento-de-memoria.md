---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 15
titulo: "Gerenciamento de Recurso - Gerenciamento de Memória na Prática"
duracao: "09:17"
status: transcrita
conteudo_id: 590
video_id: "338ad55b-20ed-4e93-8457-6f1743edbd7c"
temas: []
---

# Gerenciamento de Recurso - Gerenciamento de Memória na Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Gerenciamento de Recurso - Como gerenciar Memória](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a14-gerenciamento-de-recurso-como-gerenciar-memoria.md) · [Gerenciamento de Recurso - Como usar no Docker Compose](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a16-gerenciamento-de-recurso-como-usar-no-docker.md) →

## Transcrição

**[00:00]** Bom, aqui eu vou fazer a mesma coisa. Eu tenho aqui o meu ambiente Docker limpo, sem container e sem imagem, sem nada aqui no meu ambiente. botando aqui, cubedev.io barra simulador do caos, que vai ser aqui a minha aplicação. Vamos rodar aqui. E agora a gente vai aumentar o consumo de memória RAM. Eu falei antes, já tinha explicado antes na na hora de cpu no consumo aqui de cpu que a memória é um pouco diferente não coloquei ali pra estourar o máximo de recurso de memória justamente pra não tomar aí um out of memory para não tomar e é o meu processo sem encerrado por falta de memória RAM.

**[01:05]** Mas eu coloquei aqui para ele aumentar o consumo em mais ou menos 1 GB de RAM. Então vamos dar uma olhada aqui. O consumo de memória não é tão preciso. Então não vai exatamente mostrar aqui 1 GB de RAM. Mas você vai ver que aqui a memória vai aumentar aqui o consumo. Se eu clicar aqui, olha lá, foi para mais ou menos ali, 1GB e 32 e tal, bateu quase 1GB a mais e depois ele caiu. Então, aqui eu estou tendo um pico de consumo de memória RAM. Aí, vai dar uma oscilada ali por mais ou menos uns 30 segundos e depois para, certo? Então agora o que eu vou fazer?

**[01:50]** Eu vou matar o meu container e vou aumentar aqui o processo consumindo a memória RAM. Vamos fazer isso aqui. Então eu vou vir aqui, docker container rs, vou pegar aqui o meu container id e vou executar docker container rm-f e vou colocar aqui, matei, beleza. E agora eu vou utilizar aqui o mesmo comando de criação, certo? Só que eu vou passar aqui os parâmetros da minha memória RAM. E aqui um ponto muito importante, eu falei da memória RAM e do memória swap. Quando eu vou executar aqui o container limitando a minha memória, eu posso limitar não só a memória RAM, mas também o uso de swap. Então, quando eu passo aqui o memory, opa, vou botar aqui o memory e defino aqui uma quantidade de memória, eu vou botar aqui muito pouco. Eua botar aqui ó o memory e definir aqui uma quantidade de memória eu vou botar aqui muito pouco eu vou botar aqui é 50 megas tá 50 megas de memória ram que ele vai utilizar então quando eu especifico aqui o uso de memória ram na quando eu digo aqui que ele vai utilizar só 50 MB de memória RAM, eu também posso limitar aqui a memória swap.

**[03:10]** Eu posso limitar os dois. Porque se eu não limitar a memória swap, ele, por padrão, vai utilizar aqui a mesma quantidade de memória RAM que eu declarei, ele vai colocar aqui na swap. E para eu especificar a quantidade de memória swap, eu tenho que fazer aqui uma continha matemática. A memória swap, eu vou colocar aqui o total de memória que eu quero que ele utilize. Então eu tenho que pegar 50 megas, que já é aqui, eu tenho que pegar aqui os 50 megas de memória RAM e somar com o que eu quero também de swap. Então, por exemplo, eu quero aqui que o meu container tenha 50 de memória RAM e também mais 50 de swap.

**[03:59]** Eu não posso colocar aqui 50 megas, eu tenho que colocar o total eu tenho que pegar a memória ram e mais o que eu quero de swap então eu vou botar 100 megas vou botar aqui 100 megas que aí o que que vai acontecer desses 100 megas que eu botei de swap 50 já estão na memória ram então ele vai ter aqui 50 MB. Certo? Então, se eu botar aqui 100 MB, ele vai utilizar aqui 50 de RAM e 50 de swap. Se eu rodar aqui, beleza. E aí, eu posso ver aqui, mas aqui ele vai me mostrar... Pode me mostrar aqui aumentando. Swap ele vai me mostrar aqui também. Então, vamos ver aqui na prática.

**[04:47]** Como é que ele vai funcionar. Vem aqui. Alto consumo de memória. Executo. Ele começa a utilizar aqui a swap também. Só que como ele está utilizando 1 giga. Ele vai acabar matando aqui a aplicação. Em algum momento ele vai acabar matando essa aplicação. Se eu pegar aqui, doc container ls, a aplicação ainda está rodando de boa, mas ele está utilizando ali a swap direto. Está ali, consumindo ali a minha aplicação. Eu vou até fazer o seguinte ao invés de contar aqui com a swap, eu vou fazer o seguinte eu vou matar aqui a swap, eu vou matar aqui a minha aplicação de novo e vou utilizar a swap, que aí fica mais claro aqui o estouro de memória e aí ele vai matar aqui com mais velocidade, deixa eu ver se ele matou aqui.

**[05:45]** Dock container RS, não. Então se eu ver aqui, dock container rm-f, se eu vir aqui, e eu vou executar aqui de novo, só que agora sem utilizar aqui swap. Eu vou botar aqui 50 MB, e aí você vai ver que ele não vai aqui swap. Eu vou botar aqui 50 MB. E aí você vai ver que ele não vai utilizar swap. Vem aqui. Deixa eu atualizar. Beleza. Deixa ele terminar aqui. Daqui a pouco ele vai zerar. Mas eu vou rodar aqui. Auto consumo de memória. Rodei. Aí ele vai aumentar aqui. A swap ele aí vai aumentar aqui a sua pele não vai aumentar porque eu não coloquei para ele utilizar a memória swap deixa eu ver aqui agora como ele tá a aula olha só aí quando eu tiro sofre fica mais claro aí o alto mesmo ele elimina logo então aqui ó ele já saiu e ele botou aqui, 137.

**[06:45]** Se eu botar aqui, código exit program 137, procurar aqui no Google, ele diz, é o out of memory, é o código de saída do out of memory. Ou seja, ele eliminou aqui o meu container por conta de falta de memória, porque eu limitei ali em 50 megas a memória aqui do meu container se eu executar aqui de novo com swap a gente já viu que ele dá uma segurada, então o swap é importante nesse ponto mas se eu colocar aqui put putz acabei matando aqui eu só mas eu vou ter que colocar o valor né mas se eu colocar aqui por exemplo é vou botar um giga 1.5 gigas né eu vou botar 2 gigas melhor aqui no caso 2 GB, e aqui 2 GB para limitar e ele conseguir executar.

**[07:48]** Porque como eu falei, quando a gente fala em memória, ele tem ali uma variação muito maior do que CPU. E aí, se eu rodar agora dessa vez, eu consigo rodar tranquilamente, por quê? Porque a minha aplicação vai consumir um giga e não tem problema dessa vez eu aloquei ali é dois dias de Ram na reserva e vai executar aí aumenta um pouquinho a CPU mas a aula ele aumentou aqui o consumo mas tá de boa eu tô conseguindo rodar minha aplicação porque o limite agora é maior do que o que eu estou realmente consumindo. Então é importante você observar isso, o uso de swap, o uso de memória da sua máquina, memória RAM da sua máquina, e tenha em mente que se estourar a memória RAM, o processo é eliminado.

**[08:46]** E um detalhe muito importante é que normalmente ambientes de cloud, ambientes de nuvem, não tem memória swap habilitada. Você vai utilizar exatamente a quantidade de memória RAM. Então, toma cuidado com isso. Por mais que às vezes você está em um ambiente de cloud e executa lá ah, pô, vou botar aqui um swap, porque putz, eu vi na aula aqui do Fabrício e tal, que segura, mesmo sendo ali uma quantidade baixa, em ambiente de cloud você não tem swap. Então, cuidado com isso.

---

← [Gerenciamento de Recurso - Como gerenciar Memória](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a14-gerenciamento-de-recurso-como-gerenciar-memoria.md) · [Gerenciamento de Recurso - Como usar no Docker Compose](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a16-gerenciamento-de-recurso-como-usar-no-docker.md) →
