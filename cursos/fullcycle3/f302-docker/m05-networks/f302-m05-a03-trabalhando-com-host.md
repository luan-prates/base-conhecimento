---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Networks"
aula: 3
titulo: "Trabalhando com host"
duracao: "03:36"
status: transcrita
conteudo_id: 6719
video_id: "e6313bc9-c55e-4a1f-8776-fb5e5f01bac0"
temas: []
---

# Trabalhando com host

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Networks](f302-m05-networks.md)

← [Trabalhando com bridge](../m05-networks/f302-m05-a02-trabalhando-com-bridge.md) · [Container acessando nossa maquina](../m05-networks/f302-m05-a04-container-acessando-nossa-maquina.md) →

## Transcrição

**[00:00]** Bom pessoal, agora eu vou falar aqui pra vocês em relação a host network. Este é um tipo de network que realmente é bem importante, bem interessante, apesar de eu Wesley particularmente não utilizar. E eu vou falar pra vocês o principal motivo também pelo fato de que eu não utilizo. Como você deve estar percebendo, eu utilizo o macOS. E no Mac essa parada não funciona, por um motivo, e isso é importante de você saber. O que acontece é o seguinte pessoal, o Docker foi feito pra rodar no Linux, ponto. O Docker é um camarada pra Linux, e acabou.

**[00:46]** E o que acontece nesse caso, quando a gente está rodando o Docker Desktop, nesse caso aqui na minha máquina que é um Mac, o que ele faz? Ele emula uma máquina virtual pra eu falar com o Docker. Então todas as vezes que eu estou utilizando o Docker aqui, meu Docker host no final das contas ele é uma máquina virtual, não é a minha própria máquina. Então o que acontece? Quando eu fizer aquele Docker no formato host, o que vai acontecer no final das contas? Ele vai estar juntando os containers Docker com a rede da minha máquina virtual, mas não com a do meu Mac. Por isso que essa parada não funciona, e por isso que eu estou gravando inclusive esse vídeo pra você ficar ligado nisso.

**[01:35]** Quando você está utilizando o Windows, mas com o WSL2, aí a parada é um pouco diferente. Porque o WSL2 é um Linux de verdade. Então aí que está a principal diferença. De qualquer forma, eu vou colocar aqui pra vocês como que nós faríamos essa parada aí caso funcionasse tudo bonitinho no meu computador. Basicamente a ideia seria o seguinte, eu colocasse em Docker, run //rm, //d, //name por exemplo nginx, e aqui eu vou colocar //network do tipo host, vou colocar o meu nginx pra rodar.

**[02:21]** E quando eu faço isso aqui, e eu coloquei o network que é o host, o que aconteceria? Quando eu acessar o meu local host, já deveria funcionar na porta 80. Por quê? Porque ele juntou a rede do Docker host com a rede simplesmente do meu container, legal? E no meu caso, como o meu host não é o meu container, eu não vou ter esse resultado. Então por exemplo, se eu der um curl aqui, local host, eu deveria em tese estar pegando a página do nginx, mas eu não vou pegar porque a minha máquina não é a máquina virtual que está rodando o Docker, e por isso que eu vou ter esse problema de me conectar.

**[03:07]** Se você estiver utilizando o Docker no Linux, você não vai ter um problema, e isso aí é muito, mas muito importante mesmo de você entender. Maravilha? Então, fica ligado nisso, e tem mais coisa pra eu te mostrar em relação a essa parte de network aqui com o Docker. Beleza? Vamos que vamos! Legendas pela comunidade Amara.org

---

← [Trabalhando com bridge](../m05-networks/f302-m05-a02-trabalhando-com-bridge.md) · [Container acessando nossa maquina](../m05-networks/f302-m05-a04-container-acessando-nossa-maquina.md) →
