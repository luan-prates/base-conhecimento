---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Introdução a AWS"
aula: 3
titulo: "Zona de Disponibilidade"
duracao: "03:23"
status: transcrita
conteudo_id: 370
video_id: "06dbf1f1-5ab6-415c-a322-ce7668b18173"
temas: []
---

# Zona de Disponibilidade

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Introdução a AWS](dp14-m02-introducao-a-aws.md)

← [Região](../m02-introducao-a-aws/dp14-m02-a02-regiao.md) · [Zona Local](../m02-introducao-a-aws/dp14-m02-a04-zona-local.md) →

## Transcrição

**[00:00]** Mas eu tenho também o conceito de zona de disponibilidade. O que é uma zona de disponibilidade? Zona de disponibilidade é uma área dentro da região da AWS, dentro de uma região da AWS, onde eu tenho nada mais, nada menos do que os data centers. Então, toda vez que eu falo sobre zona de disponibilidade, eu estou falando de um data center da AWS. Então, por exemplo, se eu voltar lá no site e entrar aqui em São Paulo, eu tenho três zonas de disponibilidade. Se eu entrar aqui no Canadá Central, que eu tenho aqui o Oeste também, mas se eu entrar aqui no Canadá Central, eu tenho três zonas de disponibilidade. Então, eu tenho três áreas onde a AWS tem data aqui no Canadá central, eu tenho três zonas de disponibilidade.

**[00:49]** Então, eu tenho três áreas onde a AWS tem data center no Canadá. Na área central, claro. E quando eu falo da Virgínia, norte da Virgínia, que aí é a principal região da AWS, eu tenho aqui, ó, 12... melhor, eu tenho seis zonas de disponibilidade, tenho 12 zonas locais e 8 wavelength. Wave length, enfim. Mas, então, esse aqui, norte da Virgínia, é a principal da AWS. Se eu for olhar aqui os outros, eu tenho aqui também várias zonas de disponibilidade. Alguns eu tenho zonas locais também, outros não, certo? Bom, então aqui, quando eu falo sobre zona de disponibilidade, eu estou falando sobre um data center da AWS.

**[01:35]** E como é que fica essa estrutura? Como eu falei, eu tenho a região, que é a minha área do globo onde a AWS atua, e eu tenho as zonas de disponibilidade. Todas essas zonas de disponibilidade, elas têm conexão entre si. Por quê? Porque quando eu estou trabalhando com alta disponibilidade, quando eu quero ter uma alta resiliência da minha solução, do meu produto, da minha solução de infraestrutura, eu vou trabalhar com múltiplas zonas de disponibilidade. Por quê? Porque vamos imaginar o seguinte, se eu colocar toda a minha aplicação, toda a minha solução dentro dessa AZ2 aqui, dessa zona de disponibilidade 2, e se ela cair?

**[02:23]** Se acontecer alguma coisa com essa zona de disponibilidade? Cara, minha aplicação fica fora. Então, é uma boa prática você trabalhar dentro de uma região da AWS trabalhando com várias zonas de disponibilidade. A intenção da zona de disponibilidade é justamente essa. É criar contingência para as soluções da AWS para que caso aconteça alguma coisa com uma região não seja afetado ali a melhor caso aconteça alguma coisa com uma zona de disponibilidade não afete a região como um todo já que eu tenho ali múltiplas zonas de disponibilidade todas elas se conectam certo e aí qual é o ponto cada zona de disponibilidade todas elas se conectam certo e aí qual é o ponto cada zona de disponibilidade ela tem uma distância mínima entre elas de pelo menos 100 km certo e por conta disso entra um outro conceito que é o conceito de zona local que eu vou falar com você agora

---

← [Região](../m02-introducao-a-aws/dp14-m02-a02-regiao.md) · [Zona Local](../m02-introducao-a-aws/dp14-m02-a04-zona-local.md) →
