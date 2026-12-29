---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Primeiros passos na AWS"
aula: 3
titulo: "Como criar um orçamento e ser avisado"
duracao: "06:06"
status: transcrita
conteudo_id: 347
video_id: "58e68cb8-2b38-4a32-86b8-67b8650556be"
temas: []
---

# Como criar um orçamento e ser avisado

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Primeiros passos na AWS](dp14-m03-primeiros-passos-na-aws.md)

← [AWS Free Tier](../m03-primeiros-passos-na-aws/dp14-m03-a02-aws-free-tier.md) · [Introdução](../m04-iam/dp14-m04-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, show de bola. Então agora que você já entendeu mais sobre a camada gratuita, já entendeu sobre a responsabilidade que você tem que ter na hora de provisionar a infraestrutura no seu ambiente, não utilizar a camada gratuita em produção, de utilizar a camada gratuita para o seu estudo, eu quero te ajudar com outro ponto muito importante, que é o planejamento das suas despesas de estudo. Nós vamos criar agora o seu budget de estudo. Então, se você está colocando aí o seu orçamento de, sei lá, 10 reais, 10 dólares, sei lá, 20 dólares para estudar mensalmente, cara, vamos definir um alerta para isso, para que você não seja pego de surpresa. Por quê? Porque toda vez que você cria um recurso na AWS, você vai rodar o seu recurso na AWS, está rolando ali um taxímetro, brother. Está ali rodando, a calculadora ali está te cobrando, vai começar a rodar ali e vai te cobrar no final o uso desses serviços, você utilizando ou não.

**[01:02]** o uso desses serviços, você utilizando ou não. E por mais que você diga aí, ah, eu não vou esquecer essa parada, vai dar certo, não tem problema, Fabrício. Não, cara, vai por mim. Eu já esqueci serviço ligado, eu tenho amigos que já esqueceram serviço ligado, você já deve ter esquecido serviço ligado também, porque acontece. Então, para que você não seja pego de surpresa, vamos criar aqui um budget, um alarme para que não estogue o seu orçamento de estudo e também você pode fazer isso na sua empresa. Você pode colocar lá um budget definido pela empresa, para a sua equipe e colocar alertas para notificar olha, está estourando o budget, está para estourar e tal. Então vamos aprender como fazer isso. Aqui no terminal, né? Na tela inicial da AWS, a gente vai procurar aqui, ó, por budget, certo? AWS budget. E aí, eu vou entrar aqui em AWS budget e vou fazer o seguinte, eu vou ficar aqui, ó aqui com o create budget.

**[02:07]** Vou criar aqui o meu budget. E eu posso colocar o user template simplificado. E aqui ele vai me dar algumas opções. Ou eu posso colocar customizado. Vamos colocar aqui customizado porque ele dá mais detalhes. A gente consegue trabalhar melhor. Então, vou botar aqui em customize. Eu quero colocar um budget de custo e aqui eu vou dar um next certo e aí ele vai perguntar aqui como setar o budget qual vai ser o nome do meu budget eu vou botar aqui orçamento de estudo certo você pode botar orçamento de estudo, certo? Você pode botar orçamento de 10 dólares, orçamento de 20 dólares e por aí vai. Aqui você vai colocar o período, né? Como a gente está trabalhando com um budget mensal, eu vou botar aqui, né?

**[02:56]** Que o meu custo vai ser recorrente, vai ser mensal e vai ser recorrente. Você pode colocar diário, você pode botar anual, tanto faz. Eu gosto de colocar mensal porque a gente trabalha com salário, a gente trabalha com valores mensais. Vou colocar aqui o mês de início, vou definir aqui o meu custo como fixo, o meu budget comoo. E aqui eu vou definir o valor. Vou botar aqui 10 dólares. Você pode colocar 20, você pode colocar 30, você pode colocar 50. Tanto faz. É o seu orçamento. Então, coloco aqui 10 dólares. Vou definir todos os serviços. Certo? Vou colocar aqui padrão. Não vou colocar nada diferente. E vou colocar nada diferente.

**[03:45]** E vou dar um next. Aqui eu defini o meu budget e ele fala para configurar os alertas. Para que quando eu estiver chegando ali para estourar o meu orçamento, ele vai lá e me notifica. Então aqui eu vou adicionar um alerta. O alerta eu posso colocar baseado na porcentagem que tá ali pra chegar no meu budget. Então você pode colocar, por exemplo, um alerta quando estivesse chegando em 50% do teu orçamento. Você pode colocar aqui também ó, valor absoluto. Você pode colocar porcentagem ou valor absoluto. No caso aqui eu vou botar porcentagem certo e aqui você vai colocar o e-mail que você quer que seja notificado você pode colocar também Amazon SNS alerta pode botar um chat bot aqui a gente vai trabalhar com e-mail e aí eu vou botar aqui, ó, Fabrício, arroba, cubidev.io, vai ser o meu e-mail de notificação.

**[04:50]** Eu posso colocar aqui também outros alertas, aí eu posso botar um alerta para 50%, posso colocar um alerta para 80% e posso colocar um outro alerta para, sei lá, 100%. Você pode fazer isso sem problema vou colocar aqui dois alertas tá colocar aqui ó dois alertas certo e agora eu dou um next opa dou um next aqui e aí que ó ele me mostra os dois alertas que eu coloquei. Dou um outro Next. Aqui, eu vou revisar o alerta de Budget que eu coloquei, o meu alerta de orçamento. E aqui, eu crio o meu Budget. Aí está lá, orçamento de estudo.

**[05:39]** Ele vai começar a te mostrar quanto você já usou. Vai botar aqui... Vai botar aqui... Depois ele te mostra um gráfico também falando quanto você consumiu em relação ao mês anterior. Então, cara, isso aqui te ajuda muito a não estourar o seu orçamento. Certo?

---

← [AWS Free Tier](../m03-primeiros-passos-na-aws/dp14-m03-a02-aws-free-tier.md) · [Introdução](../m04-iam/dp14-m04-a01-introducao.md) →
