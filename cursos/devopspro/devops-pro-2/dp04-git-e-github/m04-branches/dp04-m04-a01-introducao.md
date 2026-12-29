---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Branches"
aula: 1
titulo: "Introdução"
duracao: "04:11"
status: transcrita
conteudo_id: 27
video_id: "a85c49d1-5282-48d2-a2a3-e64f9fc6d73e"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Branches](dp04-m04-branches.md)

← [Ignorando arquivos com .gitignore](../m03-primeiros-passos-com-git/dp04-m03-a04-ignorando-arquivos-com-gitignore.md) · [Gerenciamento básico de branchs](../m04-branches/dp04-m04-a02-gerenciamento-basico-de-branchs.md) →

## Transcrição

**[00:00]** Você agora já sabe como gerenciar seus arquivos e como fazer commits no seu repositório. Mas agora vamos entender um pouquinho um conceito fundamental para se trabalhar de forma colaborativa com o Git, que é o conceito de branch. O branch nada mais é do que uma forma de facilitar o trabalho colaborativo em repositórios Git. Com o conceito de branch você consegue criar ramificações do seu projeto, versões alternativas, assim como o multiverso da Marvel, ou a linha do tempo de Volta para o Futuro, como eu falei, onde você cria um fluxo alternativo para o seu código, para o seu repositório, e depois você pode incorporar no principal.

**[00:48]** Mas como é que funciona esse conceito de branch na prática? Eu sempre vou ter uma branch principal, que vai ser a origem de tudo. Normalmente essa branch é chamada de main ou de master, em casos mais antigos. Hoje, atualmente, você vai ver mais como main. E a partir dessa branch principal, eu vou criando ramificações, eu vou criando fluxos alternativos para o meu código, onde eu vou desenvolver em cima dessas ramificações e depois, futuramente, em algum caso, eu queira juntar com a minha branch principal, eu vou lá e faço a junção, faço o merge da minha branch ramificada com a branch principal. Eu tenho diversos tipos diferentes de branch.

**[01:37]** Eu posso ter a main ou master, que são as minhas branches principais. Eu posso ter a minha branch de desenvolvimento de developer onde o meu ambiente de desenvolvimento vai estar nessa branch eu tenho branch de features onde eu vou adicionar features para minha branch principal futuramente então digamos o seguinte eu tô trabalhando em um projeto eu preciso ter cadastro de usuário e cadastro de produto. Eu peguei ali o cadastro de pessoa e cadastro de produto. Eu vou pegar ali o cadastro de pessoa para fazer e alguém da minha equipe vai pegar lá o cadastro de produto para fazer. Então eu vou criar uma ramificação a partir da branch principal que vai ser a branch de feature cadastro de pessoa para colocar essa nova feature e a outra pessoa que está no projeto vai criar a outra branch para cadastrar o produto. Nós dois vamos desenvolver e em algum momento quando eu terminar a minha feature, o cadastro de pessoa, eu vou lá e vou juntar com a branch principal.

**[02:48]** E a pessoa que está trabalhando lá no projeto, também cadastrando o produto, vai fazer isso também. E aí, nós vamos ter os dois recursos juntos na linha principal. Então, sempre que eu vou criar um novo recurso na minha aplicação eu vou utilizar uma branch de feature eu tenho também branch de hotfix que são branch para corrigir problemas corrigir bugs então eu crio essa branch justamente para isso tenho branch de release onde eu vou ali testar uma nova entrega e também tenho já falei a branch de master então são esses tipos de branch então esse é um tipo de branch que eu posso trabalhar e pra juntar para fazer a junção de branch na minha branch principal eu tenho algumas técnicas diferentes eu posso utilizar merge eu posso utilizar rebase e alguns casos onde eu quero pegar e algumas alterações de código eu vou utilizar o cherry pick calma que eu falando assim parece muito complexo muito difícil onde é que eu vou utilizar cada um desses caras calma que agora que eu já te expliquei o conceito vamos ver na prática como fazer a criação de branch, fazer o uso de merge, fazer o uso de rebase e também o uso de cherry pick.

---

← [Ignorando arquivos com .gitignore](../m03-primeiros-passos-com-git/dp04-m03-a04-ignorando-arquivos-com-gitignore.md) · [Gerenciamento básico de branchs](../m04-branches/dp04-m04-a02-gerenciamento-basico-de-branchs.md) →
