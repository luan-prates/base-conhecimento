---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Elastic Kubernetes Service"
aula: 3
titulo: "Valores do EKS"
duracao: "06:43"
status: transcrita
conteudo_id: 1008
video_id: "c02a0e08-7a28-42a9-831b-7848561a625a"
temas: []
---

# Valores do EKS

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Elastic Kubernetes Service](dp14-m12-elastic-kubernetes-service.md)

← [O que é o EKS ?](../m12-elastic-kubernetes-service/dp14-m12-a02-o-que-e-o-eks.md) · [Link Valores do EKS](../m12-elastic-kubernetes-service/dp14-m12-a04-link-valores-do-eks.md) →

## Transcrição

**[00:00]** Agora vamos falar de preço do EKS na AWS. Um ponto muito importante. Como esse vídeo aqui está sendo gravado, pode ser que os valores, a forma de cobrança, mude em relação ao momento que você está vendo esse vídeo. Então, eu vou pegar o link, que a gente vai consultar aqui a calculadora da AWS, e vou colocar aí embaixo na plataforma para você conferir se estão os mesmos valores, se a cobrança é a mesma, é importante você ficar de olho nisso. Agora, outro ponto também importante é que o EKS não está naquela camada gratuita da AWS, no free tier, no free tier, enfim, da AWS. Então, não importa se você tem menos de um ano, se você está nesse momento que o free tier, o free tier, enfim, está ativo, você vai ser cobrado em relação ao uso do EKS.

**[00:59]** Mas, como eu já falei algumas vezes aqui, se você utilizar sabiamente, criando ali, destruindo, tudo com terraform que você vai aprender aqui, você vai gastar o mínimo possível. E é muito importante que você invista para você ver como realmente a ferramenta funciona. E não espere simplesmente cair em um projeto que tenha o EKS para saber como realmente funciona. Porque para você vender a ideia de utilizar essa fantástica ferramenta, você precisa saber como ela funciona. Mas vamos lá. Eu abri aqui a página que fala sobre o preço do EKS, e é importante você entender o seguinte. O EKS, se você simplesmente criar o Cluster Kubernetes sem nenhum Node Group, sem criar nada, sem rodar nenhuma aplicação, você já vai ter cobrança.

**[01:49]** Ele cobra aqui 10 centavos de dólar por hora do cluster EKS criado. É claro, esse valor varia de região para região. Quando você cria o cluster Kubernetes com EKS, você vai definir uma região para você trabalhar. Então, é importante você saber qual é o valor exato daquela região que você está utilizando. Então, você vai ser cobrado aqui 10 centavos por hora do cluster e você também vai ser cobrado pelos recursos computacionais. O EC2 ou o Fargate que você estiver utilizando, você vai ser cobrado também. E você tem também um suporte estendido, onde entra uma cobrança diferente, de 60 centavos de dólar por hora.

**[02:38]** E aqui já inclui esse valor de 10 centavos de dólar pelo cluster, que é o que está aqui em cima. Então você tem aqui o valor de 60 centavos de dólar por suporte estendido e você tem aqui 10 centavos de dólar num valor normal. Olhando aqui a calculadora da AWS, deixa eu botar aqui, deixa eu botar aqui, AWS Cal deixa eu botar aqui, ó, AWS calculator, é, calculator.aws a gente consegue criar uma estimativa de preço, certo? Colocando aqui a nossa região a melhor, aqui é o tipo que eu vou trabalhar, no caso eu vou trabalhar com região, posso botar aqui o norte da Virgínia e procurar aqui, ó o EKS e aí vai mostrar aqui para mim para eu configurar o coloca aqui o cluster kubernetes coloca aqui é qual vai ser o tipo que eu vou trabalhar se eu vou trabalhar com suporte estendido ou não no caso aqui eu não vou e ele vai me mostrando aqui ó o valor Então aqui, por mês, eu vou ter que investir 73 dólares só pelo cluster Kubernetes.

**[03:49]** Se eu mudar a região, vamos botar aqui, por exemplo, Brasil. Vou botar aqui em São Paulo. Você vai ver que o valor pode mudar. Aqui no caso não muda, então esse valor aqui de 10 dólares, ele é fixo, importa que qual que você qual região que você esteja trabalhando mas se eu quiser adicionar aqui as s2 fargate e tudo mais você vai ser cobrado por isso também e aí você sabe que o s2 o fargate ele varia dependendo da região que você está trabalhando. Mas nesse momento que eu estou gravando aqui, o cluster tem um valor fixo, não tem diferença em relação à região. Mas isso pode mudar com toda certeza.

**[04:37]** E um ponto também importante. Aqui, no caso, você paga pelo cluster. Alguns cloud providers não te cobram esse valor. Então, esse modelo de cobrança, esse modelo de preço não é para todos os Cloud Providers. Isso aqui que eu estou falando é específico para a AWS. Ah, quer dizer que é mais barato ou mais caro no outro? Não necessariamente. Pode ter alguma alteração ali que a AWS seja um valor mais em conta do que em outro Cloud Provider, mas o ponto é, quando você está criando aqui o cluster Kubernetes, você é cobrado, você é cobrada por cada cluster, então como é que você vai dimensionar o seu ambiente pode fazer sentido você criar um crosta kubernetes maior do que ter ali vários crostas kubernetes por conta dessa cobrança aqui adicional é claro que se você está trabalhando com ambiente de produção e desenvolvimento interessante é você separar mas quanto mais crostas você tem mais você vai pagar porque você tem esse valor aqui individual, certo?

**[05:47]** Bom, entendido aqui, eu espero que você tenha entendido um pouco como é o modelo de cobrança aqui do EKS, os valores. Lembrando, além disso que eu mostrei desse cluster Kubernetes que você vai ser cobrado, tem ali os recursos computacionais. Então, a melhor forma de você saber quanto você vai pagar ali de uma forma estimada é você abrir a calculadora da AWS, definir ali o que você pretende construir e aí ele vai te dar um valor estimado. E aí tudo depende também do contrato que você tem, se você vai utilizar instâncias spots, on demand, enfim. Tudo isso é uma estimativa. Então entra aí embaixo, vai estar o link aí, entra no link da calculadora, da tabela de preço do EKS e vê quanto está custando nesse momento.

**[06:36]** Agora vamos realmente criar o nosso cluster Kubernetes utilizando o Terraform.

---

← [O que é o EKS ?](../m12-elastic-kubernetes-service/dp14-m12-a02-o-que-e-o-eks.md) · [Link Valores do EKS](../m12-elastic-kubernetes-service/dp14-m12-a04-link-valores-do-eks.md) →
