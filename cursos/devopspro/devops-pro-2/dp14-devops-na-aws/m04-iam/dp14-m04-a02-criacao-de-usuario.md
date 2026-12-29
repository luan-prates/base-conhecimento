---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "IAM"
aula: 2
titulo: "Criação de Usuário"
duracao: "06:53"
status: transcrita
conteudo_id: 349
video_id: "b70df6d7-e396-4a8f-8836-ecdc85133a6c"
temas: []
---

# Criação de Usuário

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [IAM](dp14-m04-iam.md)

← [Introdução](../m04-iam/dp14-m04-a01-introducao.md) · [Multi Factor Authentication](../m04-iam/dp14-m04-a03-multi-factor-authentication.md) →

## Transcrição

**[00:00]** Então, o que a gente vai fazer agora? A gente vai entrar aqui no painel novamente da AWS, vou entrar aqui na tela inicial novamente, e eu vou fazer o seguinte, eu vou vir aqui e vou buscar o IAM, certo? Aqui, ó, Gerenciamento e Acesso de Recursos da AWS. E aqui, eu vou ter a tela justamente com toda a parte de gerenciamento aqui, onde eu vou ter os meus user groups, o meu user, a minha role e as minhas policies. Então, a primeira coisa que eu vou fazer aqui é, para não utilizar mais o usuário root, para não utilizar mais o usuário raiz da AWS, é criar um usuário administrador para ser o seu usuário de uso nos seus estudos.

**[00:51]** Vai administrar os seus recursos da AWS. Então eu vou criar aqui o user, vou vir aqui em user e vou adicionar o user. Vou botar aqui estudo. Vou criar aqui um Vou botar aqui estudo. Vou criar aqui um usuário simples de estudo. E aí, aqui, eu vou botar que esse usuário vai ter acesso ao console da AWS. Ele vai ter acesso aqui ao terminal web da AWS. Ele vai pedir para especificar o usuário no Identity Center, eu não vou fazer isso, eu vou criar ele como um usuário IAM, eu posso pedir para autogerar a senha, para ele gerar randomicamente a senha, eu não vou fazer isso, eu vou criar aqui uma senha, eu vou botar aqui senha, arroba, 1, 2, 3.

**[01:45]** Beleza? Depois eu vou deletar esse usuário. Então, não adianta vocês pegarem esse usuário. Eu vou botar aqui para mostrar a senha e tal. Eu posso botar para o usuário ter que alterar a senha quando logar. Eu não vou fazer isso. Eu sou eu mesmo que estou criando, eu mesmo que vou usar. Dou um next aqui. E olha aqui que interessante. Eu posso adicionar esse usuário a um grupo. Eu posso copiar as permissões para esse usuário. Ou eu posso, olha aqui, botar as políticas diretamente nesse usuário. Eu posso pegar uma policy e adicionar direto nesse usuário. Então, eu poderia vir aqui e colocar o administrator access direto no usuário.

**[02:37]** Inclusive, se eu expandir aqui, a gente vê essa estrutura JSON que eu falei agora há pouco. Tem várias outras policies aqui. Eu posso botar aqui, por exemplo, o SCR e aí aqui eu tenho o SS o SC2 Instance, eu tenho o AWS Elastic Binstalk, eu tenho aqui EKS, que são as policies do EKS, a gente vai trabalhar com esse carinha depois, tem diversas policies já pré-definidas. Aqui no caso, eu não vou fazer essa vinculação direta do Administrator Access.

**[03:28]** Por que eu não vou fazer isso? Porque, cara, eu não vou botar diretamente no usuário. Fica muito ruim de administrar dessa forma, vinculando diretamente no usuário. O que eu vou fazer aqui vai ser o seguinte. Eu vou adicionar aqui o usuário a um a um grupo a mas eu não criei ainda o grupo vamos criar aqui ó eu tenho aqui ó como criar um grupo e aí eu posso criar o grupo que vai ser administradores dessa forma aqui e aí eu boto Administrator Access, vou criar o User Group, ele vai me mostrar aqui o grupo de usuário, e aí eu venho aqui e dou um Next. Venho aqui, beleza. Um outro ponto importante também, quando você vai criar objetos na AWS, é adicionar tags.

**[04:20]** O que é a tag? São elementos chave-valor, são pares de dados chave-valor, onde você coloca informações referentes àquele objeto. Você pode colocar, por exemplo, o nome do projeto que esse usuário está vinculado, a equipe, a squad e por aí vai. A gente pode botar aqui, squad, colocar estudo. E aí, eu vinculo esse objeto a essa tag. Então, fica muito mais fácil de você gerenciar e organizar os seus objetos na AWS. E quando eu falo de tag, eu digo assim, para tudo, cara. Quando você cria SC2, GPC, cara, qualquer objeto da wf você pode vincular tags e é uma boa prática fazer isso então aqui eu vou criar e beleza que que acontece aqui agora ele vai me mostrar o link de acesso direto a esse a tela de autenticação hoje ele vai me dar na verdade o meu aí dia que da conta tá se eu vir aqui ó eu tenho meu account aí de se você bater aqui é o mesmo e aqui através dessa url aqui eu vou abrir com uma aba anônima eu consigo autenticar na usuário aqui diretamente.

**[05:46]** Eu já tenho aqui o ID da conta preenchido, tenho aqui o nome de usuário, certo? E tenho aqui também a senha que eu criei para poder fazer a autenticação. Então, deixa eu vir aqui, está lá, esse carinha já estou aqui autenticado já tá aqui de boa usuário já tá aqui criado já posso utilizar de boa por Fabrício mas eu não quero utilizar aquela URL não tem problema posso sair aqui fazer um sign out fazer aqui o login e aí olha como é que fica a tela ele vai pedir sempre o id da conta eu tenho que ter o id da conta aqui o user e a senha ou se você for logar como root colocar aqui ó o e-mail de usuário do root certo posso colocar aqui é diretamente E aí você vai entrar como root Que é o teu usuário raiz Você vai colocar aqui o e-mail E vai funcionar também de boa Certo?

---

← [Introdução](../m04-iam/dp14-m04-a01-introducao.md) · [Multi Factor Authentication](../m04-iam/dp14-m04-a03-multi-factor-authentication.md) →
