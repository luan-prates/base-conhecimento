---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "ECR"
aula: 3
titulo: "Valores ECR"
duracao: "03:45"
status: transcrita
conteudo_id: 997
video_id: "243154f7-de9f-4c1b-8677-87d3eaa4209f"
temas: []
---

# Valores ECR

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [ECR](dp14-m10-ecr.md)

← [Introdução ECR](../m10-ecr/dp14-m10-a02-introducao-ecr.md) · [Link uteis](../m10-ecr/dp14-m10-a04-link-uteis.md) →

## Transcrição

**[00:00]** Bom, vamos falar agora um pouquinho sobre o preço para utilizar o ECR. Eu vou colocar um link aí embaixo na plataforma com o site aqui da ECR, esse site que eu estou mostrando aqui para você, onde você vai conseguir ver os valores, um valor estimado de uso do SR. A vantagem na hora de utilizar o SR é que você tem aqui uma camada gratuita. Você pode utilizar aqui, como um cliente novo, você pode utilizar o SR em até 500 MB de armazenamento em repositórios privados por um ano, então se você está na camada gratuita do SR, você pode utilizar aqui, é claro eu estou deixando o link aí embaixo para você assistir para você acessar essa informação na hora que você está assistindo essa aula, porque pode ser que mude, dependendo da AWS, então por isso que eu sempre deixo o link aí embaixo.

**[01:11]** Mas você vai ver que utilizar o SR não é algo extremamente caro. É claro que um ponto muito importante é o tamanho da sua imagem, por isso que é sempre importante você pensar na ot o tamanho da sua imagem por isso que é sempre importante você pensar na otimização da sua imagem para você colocar ali o mínimo possível, utilizar multistage build quando for necessário para você economizar com espaço de armazenamento e também transferência dos dados que é basicamente os custos que você vai ter aqui em relação ao SR então ele tem aqui ó uma camada de preço onde o armazenamento custa mais ou menos 0,10 dólares por gigabyte mês na em relação a a dados privados e públicos tem aqui a taxa de transferência, aqui internamente, quando a gente trabalha internamente na AWS, você tem aqui custo zero por giga, quando a gente trabalha acessando externamente, ou seja, você está de fora da AWS acessando o seu SR, você vai ter aqui um custo por giga.

**[02:25]** E aí depende da transferência que você vai estar fazendo todo mês. E é claro que isso diferencia em relação à região que você vai estar trabalhando. Se eu botar aqui São Paulo, por exemplo, já tem uma alteração. Aqui estava 0,10, agora está 0,15. Se eu voltar lá, vamos ver aqui o norte da Virgínia. Cadê, cadê, cadê, cadê? Está aqui. Norte da Virgínia está aqui. Ele vai para 0,09. 0,09. Então, isso vai fazer diferença. Então isso vai fazer diferença. E aqui eu tenho as transferências. E o armazenamento aqui embaixo.

**[03:13]** Sem utilizar a conta. Tem aqui o cálculo de valores. Como exemplo. É sempre uma boa prática. Você colocar aqui na calculadora de preços da AWS. E simular o seu cenário, certo? Então, quer saber exatamente quanto vai custar? Levanta a característica do seu projeto, os requisitos desse projeto e dá uma olhada no link que vai estar aí embaixo, beleza? Agora, vamos lá criar o nosso repositório no SR.

---

← [Introdução ECR](../m10-ecr/dp14-m10-a02-introducao-ecr.md) · [Link uteis](../m10-ecr/dp14-m10-a04-link-uteis.md) →
