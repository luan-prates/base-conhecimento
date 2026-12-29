---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Introdução"
aula: 5
titulo: "Service Principal"
duracao: "04:51"
status: transcrita
conteudo_id: 1110
video_id: "04b71fe6-a889-4977-b228-bdd190a93d71"
temas: []
---

# Service Principal

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Introdução](dp17-m01-introducao.md)

← [Subscription e Resource Group](../m01-introducao/dp17-m01-a04-subscription-e-resource-group.md) · [Azure CLI](../m01-introducao/dp17-m01-a06-azure-cli.md) →

## Transcrição

**[00:00]** Bom, você já entendeu então como é que funciona o gerenciamento da nossa conta, criação da conta, a parte de billing e também criação de recurso. Mas tem um outro ponto muito importante aqui que a gente não pode deixar passar batido, que é a parte de segurança. Como é que eu faço para gerenciar os meus usuários, criar as minhas contas dentro do ambiente do Azure? Então tem alguns conceitos aqui que você precisa saber é o primeiro é o entra aí de certo o que que é o entra aí de o entra aí de ele é o serviço de gerenciamento de identidade e acesso da Microsoft é o nosso aqui ó e am identity and access Manager certo tudo isso é feito pelo entra aí de e abaixo do entra aí de ou melhor utilizando o entra aí de eu vou criar aqui o meu tenente certo e o que que é o tenant? o tenant ele representa uma instância do EntraID associada a uma organização a uma empresa normalmente você também vai ouvir principalmente quando a gente fala no nome anterior do EntraID que era o Ag Active Active Directory, você vai ter aqui também o tenant sendo chamado de domínio de organização.

**[01:34]** Você pode ver isso muitas vezes em outros lugares. Domínio da minha organização. Mas, na verdade, o tenant nada mais é do que uma organização criada com o serviço Entra ID na sua conta. Você pode ter várias organizações na sua conta. Vou mostrar aqui um, a minha conta padrão, onde eu consigo gerenciar aqui os meus usuários e também os meus grupos, que no caso aqui eu só tenho um usuário só, mas se você olhar aqui em Suite eu aqui direto na minha conta que o suíte da Erecto você vai ver que além do meu diretório padrão ou seja o meu tenente padrão aqui que é o que eu tô utilizando eu tenho outros dois ó eu tenho aqui o veronese tem aqui o da Microsoft então aqui no caso eu tenho três tenente vinculados aqui à minha conta.

**[02:45]** E aí você pode ter aqui vários tenentes diferentes e aí cada um você vai ter o seu usuário, vai ter o seu grupo e o permissionamento. Então o tenant nada mais é do que isso. Dentro do tenant você vai ter aqui os seus users. Aqui dentro você vai ter os seus users aqui ó dentro que você vai ter os teus users e você vai ter também os seus service principal o user ele é o usuário não Fabrício Veronese ou aí o seu usuário e o que que é esse service principal service principal ele é um objeto de identidade do Azure onde você consegue vincular permissões para scripts, aplicações e até outros recursos.

**[03:34]** Então, toda vez que você for criar uma aplicação e você vai precisar interagir ali com o Azure, ou você vai precisar ali criar uma pipeline que vai fazer um deploy ou vai criar um recurso no Azure, ou você vai precisar ali criar uma pipeline que vai fazer um deploy ou vai criar um recurso no Azure, você vai criar aqui um service principal para isso e dar ali as permissões para que ele faça aqui toda a operação então controle de permissão para o seu usuário para a pessoa autenticar e trabalhar com é juízo você vai fazer com o user quando você vai trabalhar com automações com inscritos ou com aplicações você vai utilizar aqui o service principal então é importante você saber isso para poder criar aqui a permissão correta, eu vou mostrar como fazer isso com o Terraform aqui, criar um service principal para fazer essas integrações mas é importante você entender aqui essa estrutura beleza? Então agora vamos aprender também um outro passo muito importante que é a utilização do Azure CLI Que a gente vai utilizar muito aqui para as nossas automações

---

← [Subscription e Resource Group](../m01-introducao/dp17-m01-a04-subscription-e-resource-group.md) · [Azure CLI](../m01-introducao/dp17-m01-a06-azure-cli.md) →
