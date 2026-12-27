---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 8
titulo: "Aprofundando nos Detalhes"
duracao: "07:45"
status: transcrita
conteudo_id: 18118
video_id: "644e6d12-83fb-4510-a828-970172e87bbd"
temas: []
---

# Aprofundando nos Detalhes

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Gerando Gráfico de Acompanhamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a07-gerando-grafico-de-acompanhamento.md) · [Planejando Refatoração](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a09-planejando-refatoracao.md) →

## Transcrição

**[00:01]** Bom, pessoal, vamos dar uma aprofundada agora nisso para você entender que esse gráfico apenas não é um gráficozinho bonito, mas que você vai usar ele forte no seu dia a dia, tá? Então, eu vou dar um exemplo aqui para você, tá? Se você olhar aqui, eu tenho o meu main sequence, então a ideia é que quanto mais eu esteja perto dessa linha, melhor a minha proporção em relação à abstração. E instabilidade da minha classe. Então, se eu olhar esse cara aqui, você vai perceber que ele tem uma abstração, ou seja, ele chama uma abstração, ou seja, é 0.33. Ele tem 0.75 de instabilidade. E ele tem 0.08 de distância, ou seja, perto ali do meu tracejado verde. Então, no final das contas, ele depende de três caras.

**[00:57]** E o CA, o aferente dele, um cara depende dele. E um ponto interessante é, por que a abstração dele é 0.33? Porque ele depende de uma interface. Então ele não é 100% instável. Como ele depende de uma interface, a instabilidade dele não é total. Então ele está perto de um equilíbrio aqui para a gente. Agora, olha só que interessante. Se eu chegar aqui nesse quadrante, onde a gente tem a zona de dor, Aqui que a coisa pega. Se eu pegar, por exemplo, essa classe, olha só que interessante. Ela é o database.ts. A abstração dela é zero, ou seja, ela não utiliza... Ela trabalha de uma forma extremamente concreta. Ela tem a instabilidade de 0.06.

**[01:46]** Por que ela tem essa instabilidade baixa, bem baixa? Porque ela depende apenas de uma interface. A distância dela... ali da proporção entre a parte de abstração e a parte de instabilidade é muito grande, é 0.94, ou seja, 17 componentes dependem dela. Então, isso significa que se ela mudar e tiver algum problema, 17 caras têm a chance de quebrar. Então, é muito forte isso e... tem um alvo muito grande de refatoração no final das contas, olha só que interessante, galera, esse gráfico não é um gráfico só bonito, pra mim, quando eu olho esse sistema, eu vejo que essa classe aqui, ela tá pedindo pra ser refatorada, ou ela é um ponto crítico no sistema que eu tenho que ter cuidado, tá?

**[02:33]** Pra não colocar mais gente importando dela. Talvez eu possa criar uma interface e, aos poucos, fazer com que quem dependa dela, depender dessa interface e ajustar essa dependência. Então, todo mundo que está nessa zona de dor é alvo de uma possível refatoração. Tem umas bolinhas menores aqui, mas o que acontece? Ela não é tão expressiva ali no sistema, porque ela acaba sendo mais estável, mais concreta, mas... ela não é um cara ali com uma, vamos dizer, com muita gente. Ou seja, às vezes você tem algumas classes concretas, acontecem esses acoplamentos fortes, mas não é algo muito grande. Se você olhar aqui, ela está na zona de dor, mas ela depende de um e dois dependem dela.

**[03:22]** É muito diferente de 17 caras dependerem dele aqui. Agora, na prática, o que acontece? Você pega esse gráfico, mapeia os caras que você quer refatorar ou que você quer ter cuidado, Ajusta isso, gera esse gráfico de novo e aí vira um game pra você. Quanto mais bolinha você tirar daqui, melhor você vai estar deixando, entre aspas, a saúde do sistema, e essa saúde eu quero dizer em relação ao acoplamento, não estou dizendo em nível de código, em nível de qualidade de código, de estabilidade e etc. O que eu estou dizendo aqui é tirar caras de um nível de dor grande em relação ao acoplamento do sistema. Aqui eu tenho o inverso. Eu tenho os caras extremamente instáveis aqui para mim. Então se eu clicar nesse cara, olha só.

**[04:09]** Ele é uma classe deus, no final das contas. Por quê? Ele tem uma instabilidade alta, porque muita gente depende dele. Mas, ao mesmo tempo, ele depende de 15 caras. Então, ele é muito instável. Ou seja, ele chama muita gente, tá? Somente três caras dependem dele. Então, ele tem ali uma instabilidade muito grande. Ele tá no oposto, tá? Enquanto aqui um monte de gente depende dele, esse cara aqui, ele depende... de muita gente. Então ele tá no inverso, tá? Porém, tá? Apesar dele estar nessa instabilidade grande, né? Ele não é algo que pode afetar fortemente o sistema. Como assim?

**[04:56]** Ele é instável porque ele depende de muita gente no final das contas, mas se ele mudar, ele não quebra o sistema. Ele meio que se... autoquebra, né? Agora, se esse cara da zona de dor quebrar, ele afeta o sistema inteiro. Então, por isso que essa zona de dor acaba sendo mais forte. E aqui, eu tenho um outro cara que ele tá quase na zona de inutilidade. Por quê? Ele é uma abstração, tá? Aqui nesse caso, que é o Payment Gateway. Ele é 100% uma abstração. A instabilidade dele é média e a distância dele é média. Por que que é média? Porque eu tenho uma classe... que utiliza ele apenas, e um cara depende dele. Por outro lado, tem um outro Payment Gateway que não está utilizando ele. Então, por isso que ele acaba caindo meio que nesse meio do caminho.

**[05:50]** E por que ele está perto aqui, já numa zona de inutilidade? Eu tenho uma interface que é utilizada apenas por uma pessoa, por um componente. Então, é uma interface para um arquivo. Ou seja, é quase que, entre aspas, inútil se eu tiver que criar uma interface que vai funcionar apenas para um arquivo. Dependendo, isso pode ser over-engineered. Agora, se eu tenho uma interface que vários arquivos utilizam, ele, provavelmente, sai dessa zona de inutilidade. A zona de inutilidade total é quando você tem uma interface que ninguém utiliza. Aí é super inútil no final das contas. Nesse caso... tem uma utilidade de um cara só. Ele depende de um, um depende dele, e aí a gente tem esse cara.

**[06:39]** Mas se você perceber, a distância dele da proporção está longe aqui. Então, a nossa ideia, no final das contas, é tentar manter a proporção aqui dos caras. Então... Essa aqui é a ideia desse gráfico, tá? Aqui eu botei que você pode fazer por pasta, às vezes seu projeto é muito grande, e obviamente você não precisa usar exatamente esse script, exatamente esse gráfico, tá? Aqui tem a legenda, né? E aqui tem algumas métricas, e essas métricas mostram a fórmula que foi utilizada apenas aí para que você coloque, não quero trazer isso como matemática. Agora, novamente, por que eu estou dizendo que isso é importante? Porque agora eu vejo o meu sistema, eu vejo a zona de dor, e nas próximas aulas, o que vai ser meu objetivo? É gerar novamente esse gráfico, mas com muitos desses caras aqui refatorados para a gente conseguir ter uma ideia de como que mudou a proporção e a gente conseguiu tirar caras da zona de dor da nossa aplicação.

**[07:36]** E aí a gente começa a ver que esse monte de cálculo, esse monte de nome, começa a fazer sentido porque eu vou deixando o meu sistema mais saudável. Fechou? Então vamos nessa

---

← [Gerando Gráfico de Acompanhamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a07-gerando-grafico-de-acompanhamento.md) · [Planejando Refatoração](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a09-planejando-refatoracao.md) →
