---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Introdução"
aula: 4
titulo: "Subscription e Resource Group"
duracao: "07:21"
status: transcrita
conteudo_id: 1109
video_id: "c362f7a8-6352-47d9-8cd0-71a62228aa2b"
temas: []
---

# Subscription e Resource Group

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Introdução](dp17-m01-introducao.md)

← [Criação da conta no Azure](../m01-introducao/dp17-m01-a03-criacao-da-conta-no-azure.md) · [Service Principal](../m01-introducao/dp17-m01-a05-service-principal.md) →

## Transcrição

**[00:00]** Quando a gente começa a utilizar aqui o Azure, tem alguns conceitos que são muito importantes para trabalhar com o gerenciamento da nossa conta e também dos nossos recursos. Tem dois elementos chaves aqui que eu quero falar com você agora. O primeiro é a Subscription e o segundo é o Resource Group. O que é uma Subscription? O que é um Resource Group? o resource group. O que é uma subscription? O que é um resource group? A subscription é nada mais nada menos do que a nossa assinatura no Azure, que funciona como a nossa conta para que a gente consiga criar os recursos. Cada subscription aqui vai ter um limite de recursos que eu posso criar. Então, quando eu tenho ali a minha subscription, tenho ali a minha conta no Azure com os meus dados de pagamento, eu vou ter uma subscription.

**[00:55]** E essa subscription tem limite de recursos que eu posso criar. E eu posso usar a subscription para organizar aqui o meu custo em relação a equipe, projeto, departamento ou qualquer outro tipo de organização. Posso colocar também por ambiente. Então eu posso, por exemplo, criar a subscription para a minha equipe de um determinado produto ou de produção ou, ou de homologação, e por aí vai. E é legal você fazer esse tipo de organização, porque como a subscription está vinculada à parte de cobrança da sua conta, com seus dados de pagamento, você consegue separar origem do pagamento, pode botar cartões de crédito diferentes, você tem controle de custo e por aí vai.

**[01:46]** Eu, vindo aqui na minha conta, se eu vir aqui, eu tenho a opção de subscriptions, certo? E você vê que eu tenho aqui duas subscriptions, eu tenho aqui uma de uso pessoal e eu tenho aqui uma assinatura do Visual Studio Enterprise. Inclusive aqui, ele mostra o custo de cada uma das subscriptions. Você vê que essa subscription aqui, eu estou com ela zerada. E quando você vê aqui a outra, tem aqui R$37,07. Se eu entrar aqui na minha subscriptionpt eu consigo ver mais informações ó eu posso colocar aqui ó alertas de custo na eu posso adicionar aqui um alerta de custo eu posso definir aqui também um budget para poder adicionar para poder ter um controle aqui da minha conta eu tenho aqui os dados de uso de pagamento e por aí vai então uma subscription é uma conta onde eu vou ter ali é uma cobrança vinculada e cada subscription ali dentro de cada subscription eu posso criar os meus recursos de cloud, os meus recursos que eu vou criar aqui no Cloud Provider, certo?

**[03:09]** E aí, esses recursos, esses objetos, esses serviços que eu vou criar, eles são atrelados a um resource group. O resource group é um grupo de recurso. Ah, Fabrício, blá, né? Mas o resource group é um grupo de recurso lógico onde eu consigo vincular os meus serviços, os meus recursos de cloud. Então, seguindo aqui a mesma ideia, onde eu tenho aqui o meu... Pior que agora eu não consegui mudar a setinha. Vamos ver aqui, estou tomando uma surra aqui do Scaledraw.

**[03:58]** Mas, bom, não tem problema, depois eu vejo aqui. Mas, seguindo aqui o mesmo princípio, onde eu tenho aqui uma subscription, que seja de uma squad, por exemplo, ou de um produto, vamos dizer que eu estou utilizando aqui o produto e-commerce, vamos botar aqui, eu tenho aqui o meu produto e-commerce com a minha subscription, e aí eu posso ter dois resource groups, um para homologação, certo? E outro para produção, caso eu não queira ter essa separação de pagamento. E por aí vai, é só uma ideia de como você pode organizar aqui e criar os seus recursos computacionais.

**[04:47]** Então aqui dentro do Resource Group eu vou ter aqui as minhas VMs. Eu vou ter aqui também os meus clusters Kubernetes. Vou ter aqui também os meus bancos de dados. Os meus databases e por aí vai. Então é feita dessa forma aqui a organização. E um ponto muito legal em relação a Resource Group, eu vou te falar aqui que é uma vantagem em relação aos outros Cloud Providers. Desculpa AWS, desculpa GCP, cloud providers, desculpa AWS, desculpa GCP, mas o conceito aqui de resource group é uma vantagem aqui no Azure, por quê? Muitas vezes, quando a gente está criando ali um recurso computacional, uma VM ou um cluster Kubernetes, não importa muitas vezes na AWS, no Google, a gente acaba esquecendo esse recurso lá ligado então como cada serviço ele cria outros componentes muitas vezes a gente deleta certos recursos, certos serviços mas deixam alguns ali e a gente acaba sendo cobrado por conta de ter deixado lá aqui não acontece isso, por quê?

**[06:04]** qualquer recurso que eu tenho aqui criado dentro de um resource group a partir do momento que eu deleto esse resource group todos os elementos são excluídos também em cascata então a eu quero dele tá aliar todos os recursos que eu criei para o meu laboratório. É só deletar o Resource Group que você criou para esse laboratório. E aí você tem a certeza de que você não vai ser mais cobrado. Não vai ser mais cobrada em relação a nada. Então particularmente essa gestão de recursos. Eu acho mais eficiente aqui no Azure. Quer dizer que o Azure é melhor? Não. Mas essa parte aqui. De gestão de recurso computacional.

**[06:51]** Controle aqui dos meus recursos. Sem dúvida. O conceito de subscription. De resource group. Ajuda muito. Porque eu tenho aqui a subscription. Representando a minha conta. E aqui o resource group representando os meus grupos de recurso no Azure então cara, você entendendo isso aqui e sabendo como utilizar, você vai ser muito mais eficiente na hora de gerenciar os seus custos

---

← [Criação da conta no Azure](../m01-introducao/dp17-m01-a03-criacao-da-conta-no-azure.md) · [Service Principal](../m01-introducao/dp17-m01-a05-service-principal.md) →
