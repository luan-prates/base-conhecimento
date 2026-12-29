---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Network"
aula: 6
titulo: "Rede Host na prática"
duracao: "04:33"
status: transcrita
conteudo_id: 542
video_id: "f70b8b67-c1c0-42c9-bf19-dcaee7d86ece"
temas: []
---

# Rede Host na prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Network](dp05-m19-network.md)

← [Como funciona a rede bridge por dentro](../m19-network/dp05-m19-a05-como-funciona-a-rede-bridge-por-dentro.md) · [Rede none na prática](../m19-network/dp05-m19-a07-rede-none-na-pratica.md) →

## Transcrição

**[00:00]** Agora, vamos entender como é que funciona a rede do tipo host. A rede do tipo host, ela trabalha direto com a interface de rede da máquina local. Então, o que vai acontecer? Ao invés de eu criar aqui o container, ligar a uma interface de rede aqui criada pelo dock, criando ali uma subrede, o que eu vou fazer? Eu vou pegar o meu container, criar o adaptador de rede aqui virtual da mesma forma não utilizando sandbox o endpoint mas essa interface esse endpoint ele vai ficar vinculado a interface de rede da minha máquina trabalhando como se estivesse na minha máquina local realmente. Na verdade, ele vai estar.

**[00:46]** Então, esse container, ele deixa de ter o isolamento a nível de network e passa a ter o isolamento só a nível de processo, porque ele vai estar na mesma rede. Então, dessa forma, aqui eu já não tenho mais nada, certo? Aqui, já não tem mais nada rodando, deletei tudo. Aqui, a minha rede também, já não tem mais nada rodando, deletei tudo. Aqui, a minha rede também, não tenho aqui nenhuma rede rodando, certo? Beleza. E eu vou fazer o seguinte, eu vou criar aqui, ó, docker, opa, faz certo, dá certo. docker container run, certo? Menos d, e aí eu vou passar aqui a network, a minha network aqui do tipo host, para fazer aqui essa ligação.

**[01:33]** E aí, eu colocando aqui o nginx, o que vai rolar? Esse cara, opa, docker container run menos D. Ah, putz, bota o nome da network, né? Faz certo que dá certo. Dessa forma. Fazendo aqui dessa forma, o que vai acontecer? Eu vou executar o nginx aqui, mas ele vai estar compartilhando a mesma rede local. Então, executei aqui. Vou colocar aqui o comando docker container inspect e pegar aqui o id do meu container e verificando, olha só, ele não tem endereço IP. Por quê? Porque ele não está ligado a essas interfaces de subrede, ele está ligado à interface da minha máquina local. E aí o que vai rolarlar o endereço ip do meu container vai ser o endereço ip da minha máquina local vai ser o meu localhost então dessa forma se eu fizer isso aqui localhost aqui com a porta 80 porque o Nginx ele roda por padrão na porta 80 tá lá ó eu tenho aqui o meu Nginx rodando. Eu nem preciso do port bind aqui para rodar o meu container, para poder acessar o meu container diretamente, porque ele já está ligado na minha rede.

**[02:57]** Mas eu não posso fazer isso aqui. Eu não posso executar novamente aqui o container, porque se eu listar novamente aqui o container, por quê? Se eu listar aqui o meu container, docker container ls, aqui, eu estou com o meu container em execução, que já estava, mas o atual deu problema. Se eu vir aqui, docker container ls, e me anunizar, pegar aqui, esse meu container, ó, que foi criado agora, pegar esse container e verificar aqui com o docker logs. Ah, ó, ele diz, ó, a porta 80 já está em uso. Ah, já está em uso porque eu peguei o meu container anterior, né, que já está utilizando aqui o meu adaptador de rede, está utilizando aqui a interface de rede, está usando a porta 80, tentei executar um outro processo utilizando a porta 80 também, e isso não pode, não rola.

**[03:59]** Então, quando você utiliza o host, você vincula aqui o adaptador de rede. E se eu vir aqui e executar o comando ip address, vamos ver o que rolou. Ele não tem aqui nenhuma interface de rede. Por quê? Porque ele já está ligado aqui direto. Certo? Então, é diferente do modelo aqui doto. Certo? Então, é diferente do modelo aqui do Bridge. Você vai estar trabalhando na sua própria rede local. Não vai ter diferença.

---

← [Como funciona a rede bridge por dentro](../m19-network/dp05-m19-a05-como-funciona-a-rede-bridge-por-dentro.md) · [Rede none na prática](../m19-network/dp05-m19-a07-rede-none-na-pratica.md) →
