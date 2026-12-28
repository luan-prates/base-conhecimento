---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Criando manifestos e Deploy no AWS EKS"
aula: 3
titulo: "Custos do EKS"
duracao: "05:27"
status: transcrita
conteudo_id: 14959
video_id: "5335e7e4-ed6c-455f-b300-549de38fa545"
temas: []
---

# Custos do EKS

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Criando manifestos e Deploy no AWS EKS](f314-m04-criando-manifestos-e-deploy-no-aws-eks.md)

← [Overview sobre EKS](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a02-overview-sobre-eks.md) · [Instalando as Ferramentas](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a04-instalando-as-ferramentas.md) →

## Transcrição

**[00:00]** Bom pessoal, os preços dos serviços da AWS são muito dinâmicos e além disso, às vezes, as formas de precificação também se alteram com o tempo. Então é muito importante que no momento que você utilizar, que você estiver procurando utilizar um determinado serviço da AWS, você consulte a documentação da AWS, o site da AWS e entenda como funciona a precificação desse serviço, tá? Então eu vou trazer aqui os preços cobrados pela AWS para utilização do EKS no momento da gravação dessa aula, porém isso pode ser alterado. Em primeiro lugar, é preciso entender que nós temos um valor fixo cobrado para a utilização do EKS. Esse valor fixo é um valor para cada cluster que nós criamos, é um valor fixo por control plane e aqui nós vamos pagar um valor de 10 centavos de dólar por hora para cada cluster que nós tivermos do EKS, tá? E isso não depende da quantidade de nós ou da quantidade de pods que nós temos no nosso cluster, simplesmente pelo fato de nós criarmos um cluster lá no EKS, nós já seremos cobrados, tá? Então a cada hora 10 centavos de dólar. Isso pode parecer pouco, mas se você fizer os cálculos aí, em um mês você será cobrado aproximadamente 72 dólares.

**[01:12]** Então é um serviço que não é muito barato, tá? E nós estamos falando por enquanto somente do control plane. Relembrando que independente da quantidade de pods, então se você não tiver nenhum pod, nenhum container rodando, ou se você tiver mil pods rodando, você será cobrado esse mesmo valor de forma fixa, beleza? Agora, quando nós falamos do data plane, vai depender do que nós utilizamos ali como recurso computacional, porque eu já mostrei pra vocês que nós conseguimos utilizar o Amazon EC2, as instâncias EC2, ou o AWS Fargate, e nós vamos pagar aí de acordo com a utilização desses serviços, mesmo que a gente esteja utilizando os Node Groups gerenciados, os Managed Node Groups, beleza? Então a AWS ela não cobra um valor específico para gerenciar um Node Group.

**[01:58]** Ela vai pagar simplesmente por a... ou ela vai cobrar simplesmente por aquilo que você utiliza desses recursos computacionais. E é claro que vai depender daquilo que você estiver utilizando. Caso você utilize EC2, você será cobrado pelas instâncias. E caso você utilize Storage, você será cobrado pelo EBS. Se você precisar de um load balancer, você vai ter que pagar por esse load balancer também. Se você estiver enviando logs para o CloudWatch, você vai pagar também pelo armazenamento desses logs lá no CloudWatch, enfim, então todos esses serviços adjacentes, serviços que compõem todo o ecossistema da sua solução, você será cobrado por eles. Está a mesma coisa o Fargate, só que é um pouquinho diferente aqui, porque no Fargate a gente não enxerga os nós, a gente não enxerga as instâncias, nós somos cobrados exatamente por aquilo, pelos recursos computacionais que cada pod utiliza de forma independente, de forma isolada, beleza?

**[02:53]** Bom, para que você tenha uma noção, não tem como nós precificarmos sem nós entendermos caso a caso, sem nós sabermos o workload que nós vamos precisar, e quando nós sabemos disso, nós podemos utilizar aqui o pricing calculator, tá? Então nós temos aqui calculator.ws, nós podemos criar uma estimativa e aqui nós vamos escolher os nossos serviços. Então caso você utilize o EC2, caso você esteja planejando utilizar o EC2, você procura aqui pelo serviço EC2, você precisa escolher a sua região, e clica aqui em configure, onde você vai escolher qual é o sistema operacional, você vai escolher o número de instâncias e o tipo da instância. Então, tudo vai depender desses fatores aqui que você vai escolher no momento de criar o seu Node Group, beleza? Então, cada instance type, melhor dizendo, tem o seu valor e assim por diante.

**[03:43]** Então, temos aqui a opção também, inclusive, de reservar instâncias, onde você paga bem mais barato, você pode utilizar Spot Instance, é bem complexo, não faz parte do nosso, do escopo aqui, nós entendemos a fundo essa parte de precificação, mas essa ferramenta aqui com certeza pode ajudar bastante, beleza? Além disso, você pode também voltar aqui, deixa eu adicionar mais um serviço, para nós vermos a parte de Fargate, né? Temos aqui o Fargate, configure, e você pode escolher, que vai ser um pouquinho mais simples, tá? Você escolhe aqui menos parâmetros, já que você não tem essa visibilidade do Instance Type, por exemplo, que é algo que você não pode escolher. Então, você define o seu sistema operacional, a sua arquitetura, a quantidade de pods, a duração de cada pod, o quanto de CPU você vai ter alocado, o quanto de memória e assim por diante.

**[04:34]** Então, a parte de storage é alocado. Lembrando que quando você trabalha com Fargate no EKS, você não pode utilizar o EBS. É uma das restrições. Se você conferir aquele site ou aquele link que eu deixei na última aula, né, para verificar ali as diferenças entre cada tipo de Node Group que você tem, sendo Managed ou Self-Managed ou Fargate, uma das limitações do Fargate é essa parte do EBS, beleza? Então, na parte de precificação é isso, e aqui eu reforço que nas nossas aulas é importante que sempre que você criar um cluster, sempre que você criar junto comigo aqui um exemplo, logo ao final da aula você já exclua esse cluster, porque simplesmente pelo fato de você deixar lá o seu cluster, você já será cobrado por 72 dólares por mês, beleza?

**[05:24]** Espero que você tenha gostado, vejo você na nossa

---

← [Overview sobre EKS](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a02-overview-sobre-eks.md) · [Instalando as Ferramentas](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a04-instalando-as-ferramentas.md) →
