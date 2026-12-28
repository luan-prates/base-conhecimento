---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Características"
aula: 1
titulo: "Componentização"
duracao: "05:04"
status: transcrita
conteudo_id: 9021
video_id: "00e5fbe8-0786-4a4f-8a67-f56b6bca19fd"
temas: []
---

# Componentização

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Características](f324-m03-caracteristicas.md)

← [Mind map](../m02-material/f324-m02-a01-mind-map.md) · [Capacidades de negocio](../m03-caracteristicas/f324-m03-a02-capacidades-de-negocio.md) →

## Transcrição

**[00:00]** Bom pessoal, nesse capítulo a gente vai falar sobre nove características sobre microserviços, baseado aí no que o Martin Fowler acredita, baseado num artigo que ele fez. Eu acredito que esses nove pontos realmente são extremamente importantes. Então vamos lá, obviamente a gente vai começar com o primeiro ponto. Eu vou colocar aqui sempre nesse documento pra gente guardar, mas eu vou pro artigo somente com algumas partes grifadas somente pra vocês se ligarem. O artigo é esse cara aqui. Depois eu vou deixar aí no curso, somente pra você poder acessar depois.

**[00:50]** Eu gerei um pdf desse cara grifado alguns pontos. Então é o seguinte, o Martin Fowler fala de diversos pontos, são nove pontos que ele coloca aqui. Se você seguir, são nove pontos que ele acaba falando. Eu quero falar sobre o primeiro ponto aqui que você tem que se ligar, que é o seguinte, quando a gente está falando também de microserviços, a gente fala de algo que nós desenvolvedores, durante, ao passar do tempo aí na história, todo mundo sempre quis. Quer fazer o que? Componentizar o seu sistema em serviços. Algo de uma forma que você possa trocar aquele pedaço do seu software, ou fazer upgrades do pedaço do seu software sem modificar outras partes do seu sistema. Sem fazer com que você acabe afetando outras áreas do sistema. Mas pra isso a gente tem que entender alguns conceitos interessantes, sobre algumas frases, às vezes a gente sai falando sobre isso no dia a dia e a gente não tem muita noção do que é cada coisa. Então é o seguinte, quando a gente fala sobre componentização via serviço, a gente está falando o seguinte, que na definição que ele está trazendo aqui, um componente, preste bem atenção, componente é uma unidade de software que é independentemente substituível e upgradable, e também a gente pode fazer o upgrade dela. Agora a gente tem que se ligar uma coisa muito importante.

**[02:32]** Por quê? Porque eventualmente quando a gente trabalha no nosso sistema, mesmo sistema monolítico, eu posso ter bibliotecas que eu faço exatamente isso. Eu consigo trocar, eu consigo fazer upgrade sem mexer no restante. Então aquilo é um componente? É, mas aquilo é considerado como uma biblioteca. E como que uma biblioteca é considerada? Ela é chamada como um componente, um programa em memory. Ou seja, está dentro de todo o processo da aplicação que está rodando. Ou seja, in memory function calls. Agora, quando a gente está falando de serviços, a gente está falando de out of process, ou seja, ela está separada, ele está separado do processo principal da aplicação. Então quando a gente está falando de um componente, aqui de forma geral, a gente está falando de um serviço que ele é out of process, e um outro ponto importante aqui também, que ele é independentemente deployável, vamos dizer assim.

**[03:48]** Ou seja, eu consigo fazer o deploy de forma independente e ele funciona de forma out of process. Se você está seguindo essa regra, você está tendo uma componentização como serviço, legal? E com isso a gente está aí falando do primeiro ponto aqui. Então vamos colocar aqui somente para a gente não esquecer. Então vamos lá, componentização via serviços. Então esse aqui é o primeiro ponto que você tem que lembrar, fica aqui a nossa colinha para a gente aqui não se perder, beleza? Então a gente tem essa componentização via serviços e a gente já sabe um componente, ele é, a gente pode substituir, a gente pode fazer upgrade e ele tem que fazer o deploy de forma independente. Show de bola? Então esse componente, ele é um serviço. Show de bola? Então no próximo vídeo a gente vai continuar e a gente vai com o segundo ponto que é extremamente interessante também. Um grande abraço e até a próxima.

---

← [Mind map](../m02-material/f324-m02-a01-mind-map.md) · [Capacidades de negocio](../m03-caracteristicas/f324-m03-a02-capacidades-de-negocio.md) →
