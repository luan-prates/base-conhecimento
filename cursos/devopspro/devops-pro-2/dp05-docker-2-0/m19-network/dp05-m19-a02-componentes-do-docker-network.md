---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Network"
aula: 2
titulo: "Componentes do Docker Network"
duracao: "06:37"
status: transcrita
conteudo_id: 538
video_id: "5ffb4cfe-b11e-4680-8fb5-8dd87a5edd9f"
temas: []
---

# Componentes do Docker Network

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Network](dp05-m19-network.md)

← [Introdução](../m19-network/dp05-m19-a01-introducao.md) · [Rede Bridge na prática](../m19-network/dp05-m19-a03-rede-bridge-na-pratica.md) →

## Conteúdo

```text
    Link para o libnetwork:
    https://github.com/moby/libnetwork
    https://github.com/moby/libnetwork/blob/master/docs/design.md
```

## Transcrição

**[00:00]** Antes de a gente ver na prática como trabalhar com o Docker Network, vamos entender primeiro o que forma a network no Docker. E quando a gente fala em rede no Docker, eu tenho dois elementos que são muito importantes. Eu tenho o Container Network Model, que é a definição de como trabalhar com rede no Docker, e também eu tenho a LibNetwork, que é a implementação desse modelo. É importante falar que a LibNetwork é um módulo que faz parte do projeto MOB, aquele projeto que é utilizado como base, open source, movido pela comunidade, que é utilizado como base lá para o Docker Deep, o Docker Demon. Então, a implementação de rede desse modelo é no LibNetwork. E é importante falar que o CNM, que é o Container Network Model, ele tem alguns elementos na sua definição que eu vou te mostrar agora. O primeiro elemento é o sandbox, ele é o isolamento da minha camada de network, da minha stack de network. Dentro do sandbox, eu vou ter todos os elementos ali de rede de uma forma isolada. Basicamente, o sandbox é o seu container. Lembra que quando eu executei lá atrás, na introdução, o one share, eu poderia isolar o meu processo a nível de processo, a nível de rede e a nível de usuário?

**[01:26]** Então, aqui o sandbox é o container sendo executado de forma isolada a nível de processo, de usuário, de network e de diversas outras coisas. Ele é o sandbox. Comparando aqui com o nosso mundo de computação tradicional que eu mostrei antes, você pode pensar no sandbox como se fosse uma máquina, como se fosse um dispositivo que você vai ligar na rede, certo? Então, puxando aqui o sandbox, certo? Ele é o meu isolamento, isolamento de rede. E aí eu vou colocar aqui, entre parênteses para ficar mais claro vou botar aqui que ele é quem ele é o meu com o treino certo e aí beleza eu tenho ali a minha camada de isolamento de rede tendo aí o meu dispositivo que eu quero conectar na rede o que eu vou ter que ter eu preciso ter o meu dispositivo de rede para conectar, eu tenho que ter ali a minha placa de rede espetada na minha máquina ou eu preciso ter o meu endpoint vinculado ao sandbox que nada mais é do que uma interface virtual de rede é como se eu tivesse pegando uma placa de rede virtual espetando lá no meu container. É importante de falar que eu posso ter mais de um endpoint em um container.

**[02:51]** Então, o endpoint, o que ele é? Vamos colocar aqui. O endpoint, ele é aqui a minha interface virtual de rede. Esse cara, ele vai fazer o que ele vai conectar o meu container dentro de uma rede e aí eu vou ter a minha network aqui onde eu vou conectar diversos outros containers é importante de te dizer o seguinte que a network aqui o tipo de network pode ser ali de diversas implementações eu tenho diversas implementações diferentes de network no doc eu tenho a network do tipo bridge que vai criar uma ponte de conexão em diversos containers como se eu tivesse esse cenário aqui ó como se eu tivesse diversos outros containers conectados a uma network no caso aqui utilizando o tipo bridge eu também tenho o tipo none onde eu não tenho nenhuma network vinculada ao meu container aí esse cara vai rodar de forma totalmente isolada eu Eu tenho a rede do tipo host, onde eu pego o meu container e conecto ao mesmo dispositivo de rede da minha máquina local.

**[04:14]** Então aquele container deixa de ter um isolamento a nível de rede em relação à minha máquina host, e começa a fazer parte da minha máquina também. Eu vou mostrar isso na prática para você. Eu tenho um MacVLAN onde eu consigo conectar o meu container a uma rede física. E aí o meu container vai fazer parte de uma rede onde eu conecto ele. E eu tenho também o overlay, que é utilizado quando eu trabalho com diversas máquinas host, diversas máquinas que tem ali o Docker D rodando para criar ali um cluster. A gente vai utilizar o overlay no Docker Swarm, quando a gente falar sobre orquestração de containers e alta disponibilidade, certo?

**[05:03]** Então, esses são os tipos de network que eu posso utilizar. Eu posso implementar outros drivers, outros tipos de rede também, certo? Mas, basicamente, você vai utilizar esse. Na verdade, eu diria que em 95% dos casos, você vai utilizar o driver, o tipo bridge, certo? É importante também te dizer que toda vez que eu falar aqui de driver, eu estou falando também do tipo bridge certo é importante também te dizer que toda vez que falar que de driver é eu tô falando também do tipo de rede certo eu vou deixar aqui embaixo no vídeo também é a documentação do libnetwork pra você dar uma olhada é importante você vê aqui na documentação a documentação dele aqui ver como é que a implementação aqui, eu também tenho a parte de design, onde eu falo sobre... a documentação fala do container network model, inclusive mostra aqui num gráfico bem interessante tudo que eu falei aqui.

**[05:58]** O Docker container, o network sandbox com o endpoint, eu tendo aqui containers que tem mais de um endpoints e eu tendo aqui ó diversas networks e cada network pode ter uma implementação pode ter ali o driver sendo utilizado de maneiras diferentes tipos diferentes de drivers certo bom essa teoria aqui eu tenho certeza que você entendeu né mas que você quer ver algo na prática para ficar mais claro. Então, agora, vamos pegar cada tipo de rede que eu falei aqui e ir a fundo, mostrando na prática como funciona para ficar mais claro aí para você. Beleza? Então, vamos lá.

---

← [Introdução](../m19-network/dp05-m19-a01-introducao.md) · [Rede Bridge na prática](../m19-network/dp05-m19-a03-rede-bridge-na-pratica.md) →
