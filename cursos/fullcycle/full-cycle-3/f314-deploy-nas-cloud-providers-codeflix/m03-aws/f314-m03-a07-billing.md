---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 7
titulo: "Billing"
duracao: "09:13"
status: transcrita
conteudo_id: 11591
video_id: "c96b3276-3c4b-489a-bd68-648254d52587"
temas: []
---

# Billing

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [Cadastro AWS](../m03-aws/f314-m03-a06-cadastro-aws.md) · [IAM introdução](../m03-aws/f314-m03-a08-iam-introducao.md) →

## Transcrição

**[00:00]** Legal, você já aprendeu a fazer o seu cadastro na AWS, você fez o seu cadastro, entendeu sobre a camada gratuita, o Free Tire, o Always Free, os testes gratuitos, mas é importante também a gente ter um controle de gastos na AWS, principalmente quando o nosso orçamento é limitado, orçamento de estudo nem sempre a gente tem aquele valor extraordinário para estudar, então é importante ter esse controle. E quando a gente trabalha num ambiente de cloud, você só paga o que você consome. Então, se você está estudando, cria os seus recursos, depois desliga, tudo bem, você vai gastar ali muito pouco. Mas pode acontecer, você já deve ter ouvido histórias assim de pessoas que esqueceram aquela parada lá ligada, foi lá almoçar, jantar e tal, não voltou e ficou ligado.

**[00:54]** Eu já passei por isso, você provavelmente já passou, se você já estuda com cloud há algum tempo, conhece alguém que já passou, mas vamos fazer com que isso não aconteça mais. Vamos aprender aqui como gerenciar os nossos custos na AWS e ser notificado caso esteja ali estourando. Então, vamos lá, vou abrir aqui a minha tela e aqui eu tenho a tela principal da AWS, você já viu essa tela, e aqui eu já tenho esse serviço aqui de billing, certo? Eu posso vir aqui em serviços, vai estar aqui billing também, que eu recentemente entrei, e aqui, para você não se perder nessa quantidade de opções aqui de serviços que nós temos, você pode vir aqui direto em Sante e botar aqui, opa, billing, e aí você vai ter aqui todo o seu controle de custos, toda a parte de gerenciamento de custos aqui da AWS.

**[01:50]** E aí, aqui diz algumas informações nesse período que eu estou gravando, aqui, o mês passado, eu gastei R$123 aqui, R$24,74. Aqui é o meu custo corrente, estou gastando pouco, mas a gente também está no início do mês, virou agora. Então, aqui você consegue ter controle sobre os seus gastos, ou visualizar os seus gastos, e aqui ele mostra o que você mais gastou, qual serviço você mais gastou, o Elastic Compute Cloud, que é o EC2, máquina virtual. Faz sentido, não é? E aqui eu vou vendo o que eu gastei mais aqui, no caso, na AWS, certo? Bom, então, aqui você tem essa visualização na parte de billing, e aqui, em gerenciamento de custos, nesse menu aqui, lateral, esquerdo, tem gerenciamento de custos, e tem aqui o budget, onde você consegue gerenciar aqui o seu orçamento.

**[02:50]** Você vê que aqui eu já tenho alguns orçamentos definidos, eu tenho aqui R$10, R$15, R$50, e eu consigo criar esses orçamentos e alarmes, certo? É importante que aqui, quando você define esse budget, ele não vai travar o consumo, mas você pode colocar a notificação de e-mail, e aí, putz, já te ajuda bastante. Eu já salvei o meu orçamento por conta desses alarmes aqui. Então, eu vou criar agora mais um orçamento aqui, que no caso vai ser de R$30, ok? Vamos lá. Eu vou vir aqui, create budget, e aqui eu tenho o budget setup. Eu posso utilizar um template ou eu posso utilizar customizado.

**[03:39]** Eu vou utilizar aqui customizado. Eu vou colocar um budget de custo, certo? Porque eu estou querendo controlar aqui o meu consumo financeiro, então, eu vou cuidar do custo. E aqui eu vou botar aqui o meu next. E deixa eu diminuir aqui um pouquinho. Aqui, ele já me mostra para eu setar o meu budget, o meu orçamento. Ele me mostra aqui a média de gastos mensais desse mês, dos meus meses. E aqui eu coloco, aqui embaixo eu coloco o período. Se eu quero mensal, se eu quero diário, se eu quero um quárter ou se eu quero anual. No nosso caso, a gente quer salvar o estouro do orçamento mensal.

**[04:24]** A gente recebe salário mensal, vamos botar aqui mensal. No caso, eu vou botar recorrente, poderia colocar para expirar. Aqui, no caso, eu posso botar o mês de início, o start month, no caso, aqui vai ser setembro. E eu posso botar aqui um valor fixo ou aqui um planner para eu ajustar aqui a forma planejada para cada período. Ou eu posso botar também ajuste automático. No caso, aqui eu vou botar fixo, eu quero fixar o valor. Não vai ser variado aqui. Poderia colocar o período do mês, cada mês, quanto que eu ia gastar. Não quero isso, quero botar aqui fixo. Aqui, no caso, eu falei que seria 30 dólares.

**[05:15]** Vou botar aqui 30 dólares, quase que eu botei 30 mil. Seria... Não ia estourar nunca, ou não, sei lá. Mas vamos ver. Aqui 30 dólares para todos os serviços da AWS. Certo? Aqui eu não vou mexer em nada. E aqui eu dou um next. E o que ele deu? Ah, não botei o nome, né? Vou botar aqui, orçamento de 30 doletas. Doletas. Vamos lá, está aqui. Então, já botei aqui, beleza, eu dou um next. E aqui ele vai falar, cara, você quer configurar alertas? Você vai adicionar aqui um alerta para caso estoure esse orçamento?

**[06:01]** Claro, por favor, quero botar isso aqui, vou deixar assim. E aí eu posso botar o seguinte, eu posso botar o alarme quando ele bater 80%, 90% ou 100% ali, ou um valor específico. No caso aqui, eu quero, sei lá, quando ele bater 90%. 90% do valor, ou seja, quando bater 27 dólares, ele vai lá e dispara para mim. Aqui, no caso, eu vou colocar o e-mail, aí eu coloco fabricio, arroba, ubdev.io, certo? Dessa forma, e aqui eu dou um next. Eu só vou confirmar, beleza, next. Aqui ele vai me dar a revisão de todas as informações, create budget, está lá, criei o meu orçamento.

**[06:51]** E agora, dessa forma, toda vez que eu estiver ali próximo de bater 30 dólares, ele vai lá e me notifica. Eu recomendo que você coloque aqui alguns, bota 10 dólares, 15, 30, 50, para você ter esse controle de orçamento. Não bota direto no limite. Vamos dizer que você especificou aí, sei lá, 50 reais para você... Vamos botar aqui em dólar. Você colocou ali 50 dólares para você de orçamento. Não vai botar um alarme só nos 50 dólares. Bota 10, bota 20, 30, 40, 50, para você ter um controle progressivo.

**[07:37]** O máximo que vai acontecer é você receber o e-mail, olhar e... Ah, não, tá, beleza, está tudo certo. Ou então, se você de repente olha... Puts, espera aí, eu não deixei nada ligado. Espera aí, deixa eu lá dar uma olhada. Faz esse exercício aí para você, cria esse budget para você, cria esses... Vamos lá, depende do teu custo, tá? Mas cria aí uns dois, três, quatro alertas de budget para o seu orçamento, beleza? Então, agora, um outro ponto muito importante é o seguinte. Sempre que a gente cria aqui o usuário na AWS, a gente faz a nossa conta, você vai receber aqui o acesso, você vai receber a sua conta com acesso root.

**[08:23]** Esse usuário aqui, Fabrício Veronês, ele é um usuário root, é um usuário raiz, como se fosse o root também do Linux. Mas utilizar esse usuário aqui no seu dia a dia não é uma boa prática, até porque esse usuário tem aqui controle de custo, consegue ver aqui todos os gastos da conta. Você não quer que alguém da equipe tenha acesso a tudo isso. Então, agora, na próxima aula, a gente vai começar a ver sobre alguns elementos importantíssimos da AWS, que é justamente o gerenciamento de usuários, de grupos, de roles e de policies na AWS. A gente vai falar sobre gerenciamento de identidade na AWS.

---

← [Cadastro AWS](../m03-aws/f314-m03-a06-cadastro-aws.md) · [IAM introdução](../m03-aws/f314-m03-a08-iam-introducao.md) →
