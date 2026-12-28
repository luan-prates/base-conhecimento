---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 6
titulo: "Cadastro AWS"
duracao: "12:02"
status: transcrita
conteudo_id: 11590
video_id: "09f36a80-4439-4ed4-922d-fbca3e7fc31e"
temas: []
---

# Cadastro AWS

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [Wavelength](../m03-aws/f314-m03-a05-wavelength.md) · [Billing](../m03-aws/f314-m03-a07-billing.md) →

## Transcrição

**[00:00]** Você já sabe os conceitos de região, zona de disponibilidade, zona local, wavelength, já sabe como é a distribuição global da AWS, como ela se distribui nos locais que vão atuar com o data center. Então, agora, o próximo passo é fazer a sua inscrição na AWS e para você entender mais sobre alguns detalhes do gerenciamento e também sobre a camada free da AWS. Então, vamos começar pelo cadastro básico. Eu vou abrir aqui, compartilhar a minha tela e essa tela aqui, essa página aqui é a página principal da AWS. Você vai entrar aqui, ó, aws.com e vai entrar nessa tela.

**[00:45]** Aqui em cima, você tem a parte de conclusão de cadastro. No meu caso aqui, eu cliquei para fazer o cadastro. No caso aí, para você, vai estar para fazer o cadastro. E aqui, eu vou entrar aqui em criar uma nova conta da AWS. E aí, essa tela aqui vai ser a tela inicial que vai aparecer para você para fazer a inscrição na AWS. É importante o seguinte, você tem que ter ali um cartão de crédito internacional para fazer esse cadastro. Pô, Fabrício, quer dizer então que eu vou ser cobrado mesmo sem utilizar? Não, mas a AWS precisa ter o cartão ali vinculado para validar que é realmente uma pessoa querendo fazer o cadastro, que ela vai conseguir pagar os valores, como é que ela vai pagar os valores em relação ao consumo.

**[01:39]** Lembrando que você vai ser cobrado conforme você consome. Então, tem que ter o cartão de crédito, não tem jeito. Se você não tem cartão de crédito internacional, você não trabalha com cartão de crédito, você não costuma ter cartão de crédito, você pode adquirir um cartão de crédito pré-pago. É só você procurar aí no Google, tem diversos serviços que te oferecem cartão de crédito pré-pago. E aí, você utiliza ele, coloca lá o que você vai precisar para pagar a AWS e está tudo certo caso você consuma, ok? Nesse cadastro aqui inicial, ele vai debitar ali, se não me engano, é um dólar, algo em torno disso e depois estorna. Então, vai ter uma cobrança inicial para validar o cartão, mas depois é estornado, você pode ficar de boa, certo?

**[02:29]** Eu não vou te mostrar aqui o cadastro em si, porque eu já tenho a minha conta, mas eu peguei aqui um PowerPoint com todas as telas de cadastro. Coloquei meus dados, o nome da minha conta, ele vai mandar um e-mail para esse e-mail que eu cadastrei aqui para fazer verificação. Coloca ali o código para verificar que você é você realmente. Depois, ele entra aqui para você criar a senha e aí tem algumas regras aqui de senha que você precisa seguir. Depois, você vai colocar suas informações aqui de contato, ok? E aí, depois, você vai selecionar aqui o plano, colocar seu cartão de crédito, a tela aqui do cartão de crédito, eu pulei no print, mas você vai colocar seu cartão de crédito também e aí vai aparecer aqui, parabéns, agradecemos por se cadastrar na AWS.

**[03:25]** Você vai clicar aqui no console de gerenciamento da AWS e vai para essa tela aqui, que é a tela principal da AWS, é o console da AWS, é toda a interface de gerenciamento de conta da AWS. Você vê aqui que, inclusive, tem aqui informações de gastos, você vê, no mês passado, eu gastei um dinheirinho aqui, tem aqui a conta que vai ser cobrada agora. Então, você consegue ver nessa tela aqui principal o seu gerenciamento de custo da AWS. Essa tela aqui vai ser sempre a que você vai utilizar para fazer a criação dos seus elementos de forma visual.

**[04:13]** É claro que você vai utilizar também terraforma, linha de comando, muitas vezes você nem vai precisar entrar aqui no terminal da sua conta, você vai só para verificar algumas informações. Mas é importante o seguinte, para você, pode ser que apareça de cara, deixa eu até fazer um zoom aqui, pode ser que apareça para você de cara tudo em português, porque o padrão dele acaba sendo português, porque a gente está no Brasil, o cadastro é feito no Brasil, mas eu recomendo fortemente que você faça o que eu fiz aqui. Coloque inglês. Ah, Fabrício, mas inglês e tal, cara, não tem jeito, você vai ter que se familiarizar com o inglês, a gente que é da área de tecnologia, sabendo muito, sabendo pouco, sabendo quase nada, inglês faz parte do nosso dia a dia.

**[05:02]** E quando você vai buscar documentação, quando você vai ver como resolver um problema, vai procurar no Google, Stack Overflow, seja lá onde for que você vai procurar alguma informação, normalmente o caminho é na interface com os comandos, com os títulos todos em inglês. Então, os termos também são em inglês. Então, utiliza o inglês, vai até te ajudar a se familiarizar mais com o idioma, praticar mais para você evoluir. Para fazer isso, você vai ver aqui na sua configuração, aqui no canto superior direito, e vai ver aqui em Settings, aqui você vai ter toda a parte de configuração do seu terminal.

**[05:49]** Deixa eu abrir aqui, beleza. E aí, você vai ter a configuração de localização e região, aí eu coloco aqui idioma inglês, é só você editar e colocar aqui. Um detalhe que também é importante, que acabei não mostrando antes, mas vou mostrar agora, é em relação à região. Você pode determinar aqui qual é a sua região principal. Eu, no caso aqui, sempre boto a última região utilizada. Você pode fazer isso também, ou você pode utilizar aqui a região padrão que você quer utilizar. Uma dica que eu dou para você, principalmente em ambiente de estudo, é para você utilizar o Norte da Virgínia.

**[06:37]** E onde é que tem essa definição? Aqui em cima também, no canto superior direito, você tem aqui Norte da Virgínia, Ohio, você pode utilizar Ohio também, não tem problema nenhum. Mas por que eu recomendo que você utilize o Norte da Virgínia ou Ohio? Porque são as zonas, são as regiões mais baratas da AWS. Fabrício, tem diferença de custo, então, na AWS, dependendo da região? Tem, tem diferença de custo. No Brasil é mais caro. Aí, putz, cara, diversos fatores. Imposto, a moeda corrente, porque o custo acaba sendo sempre na moeda corrente, um ano de obra, enfim. Dependendo de cada região que você vai atuar ali, que você vai criar os seus recursos, pode ter uma variação nos valores.

**[07:30]** Então, se você está rodando no seu ambiente de estudo, você está aqui montando sua POC, você está fazendo um laboratório, escolha aqui a Virgínia ou Ohio, que são as regiões mais baratas. Fora que são as regiões que, normalmente, a AWS coloca os seus recursos primeiro. Então, se você quer estudar uma ferramenta, quer estudar um recurso novo, provavelmente ele sempre vai estar disponível nessas regiões e talvez em outras regiões não esteja, ok? Bom, legal. Então, você fez aqui o seu cadastro, está tudo certo, se cadastrou aí na AWS, criou a sua conta. Mas tem um detalhe que é importante aqui e que ajuda muito você, principalmente, a dar os seus primeiros passos, que é a camada Always Free, a camada gratuita.

**[08:23]** Eu falei Always Free, mas, na verdade, é a Free Tire, tem também a Always Free, mas você tem a camada gratuita e você tem a camada sempre gratuita da AWS. E o que é isso? Deixa eu abrir aqui, nessa tela não, essa aqui. Se eu entrar aqui em Always Free, a AWS Always Free, se eu colocar aqui, a AWS, pô, cismei com o Always Free, né? Na verdade, é Free Tire, certa? Camada gratuita. Você vai bater aqui logo de cara, você vai ter informações referentes a essa camada gratuita da AWS. O que é isso? Quando você cria uma nova conta, você tem aí um período de 12 meses gratuitos para alguns recursos da AWS.

**[09:09]** Você tem também testes gratuitos, principalmente quando sai de um serviço novo que a AWS quer que a galera teste. Então, eles colocam muito esse teste gratuito e você também tem o sempre gratuito. E aí, sim, né? Always Free. E como é que você sabe se está na camada gratuita, se tem um Always Free, se não tem? É só você vir aqui, nessa página do Free Tire, e vir aqui. Nesse filtro, você tem os serviços que ele fala. Nível gratuito, 12 meses, 12 meses gratuito, avaliação gratuita, sempre gratuito. E você pode filtrar aqui também. Pode botar 12 meses gratuito. O que eu tenho direito nesse período de 12 meses gratuito? Você tem direito a 750 horas de EC2 por mês.

**[10:01]** Cara, é muita coisa. É muito EC2, brother. E aí, ele diz aqui, você tem direito a instâncias T2 Micro ou T3 Micro. O Linux, aí tem aqui Red Hat, SUSE. Tem também o Windows. Aqui, por mês, instâncias T2 ou T3 Micro Windows, dependendo da região. Novamente, cara, Norte da Virgínia é certo isso estar disponível. Dependendo da região, pode não estar, certo? E aqui, você tem armazenamento, banco de dados. Tem várias coisas aqui que você pode utilizar nessa camada gratuita. Fabrício, tudo que a gente vai aprender aqui no Full Cycle, tudo que a gente vai aprender aqui nesse hands-on, nesse momento de fazer o deploy no Kubernetes, no ambiente da AWS, vai ser gratuito?

**[10:56]** Não. Você vai ter ali a camada de uso do EKS, do Elastic Kubernetes Service. Esse cara, ele não está aqui no nível gratuito. Você vai pagar pelo EKS. Então, esse nosso processo aqui não vai ser 100% gratuito. Mas, você vai economizar uma grana aqui. Você vai poder usar banco de dados. Tem alguns elementos que você não vai pagar. Beleza? Show de bola. Mas agora, em seguida, eu quero mostrar para você, já que a gente está falando de cloud, que você consome, você paga pelo que você consome. Agora, eu quero mostrar para você como você faz para gerenciar o custo dos seus estudos, também do orçamento da empresa, de onde você está trabalhando.

**[11:44]** Enfim, gerenciar os seus custos aqui na AWS e ser notificado caso esteja estourando para você não ser pego de surpresa. Então, vamos lá aprender como definir um bucket, ou melhor, um bucket não, um budget na AWS.

---

← [Wavelength](../m03-aws/f314-m03-a05-wavelength.md) · [Billing](../m03-aws/f314-m03-a07-billing.md) →
