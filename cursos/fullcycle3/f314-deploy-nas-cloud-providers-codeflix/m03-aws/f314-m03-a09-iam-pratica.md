---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 9
titulo: "IAM prática"
duracao: "11:17"
status: transcrita
conteudo_id: 11593
video_id: "5d9f6440-4a25-4d3c-a1f8-8e3cd142106c"
temas: []
---

# IAM prática

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [IAM introdução](../m03-aws/f314-m03-a08-iam-introducao.md) · [EC2 introdução](../m03-aws/f314-m03-a10-ec2-introducao.md) →

## Transcrição

**[00:00]** Bom, legal. Então, agora, vamos fazer o seguinte. Eu vou abrir aqui o meu dashboard da AWS, vou abrir aqui o meu terminal web da AWS e vou te mostrar como fazer a criação de um usuário, um grupo e vincular em uma policy. Porque o que acontece? Eu aqui, no caso, eu já estou utilizando um usuário, inclusive, que eu criei, mas eu vou fazer aqui um sign-out, certo? E vou logar aqui, novamente, utilizando o meu usuário root. Opa! Não, espera aí. Opa, espera aí. Minha Alexa aqui está... Enfim, ela ficou muda. Mas, enfim, vamos lá, galera. O que eu vou fazer aqui? Eu vou fazer o login com o meu usuário root, certo?

**[00:48]** Não, deixa eu fechar aqui. Beleza, eu vou logar aqui com o meu usuário root. E o que acontece? Eu, dessa forma que eu estou aqui trabalhando, com o meu usuário root, não é uma boa prática eu utilizar o usuário root para fazer as criações dos meus serviços da AWS. Por que isso? Porque, cara, digamos que alguém invada a minha conta. Cara, vai ter acesso total. Ou então que as pessoas vão ter acesso direto a tudo que eu estou utilizando aqui da AWS. Então, não é uma boa prática você utilizar o seu usuário root. Então, o que a gente vai fazer? Eu vou criar aqui um usuário que vai ter permissão de administração para a gente utilizar nas próximas aulas, nos próximos módulos desse curso, certo?

**[01:37]** Então, vamos lá. Eu vou vir aqui em services. Vou colocar aqui IAM, certo? IAM, que é o Identity and Access Manager. Então, vou entrar aqui e a gente vai fazer o gerenciamento dos meus usuários. Aqui, como vocês já viram, eu estava autenticado com o usuário. Aqui, o user, que é o usuário aula, certo? Eu posso aqui criar outros usuários. Eu posso vir aqui, criar um usuário. Vou botar aqui, aula full cycle, aula FC. E aqui, no caso, eu posso dar permissão ou não para acessar o AWS Management Console, que é a interface web, esse terminal web da AWS.

**[02:30]** Pô, Fabrício, se você não marcar isso aqui, ele não vai conseguir autenticar aqui na interface web? É isso aí, não vai conseguir. Pô, Fabrício, mas aí por que eu vou fazer isso? Eu vou criar um usuário que não pode acessar aqui o terminal web. Eu posso criar um usuário para utilizar só linha de comando, para utilizar só no Terraform, que a gente vai ver nas próximas aulas também. Então, faz sentido, de repente, não ter acesso ao console web. Mas aqui, no caso, eu vou dar o acesso. Eu vou criar aqui um usuário no IAM. Eu posso colocar para ele autogerar a senha. Eu vou até colocar para ele autogerar a senha mesmo. Eu vou criar aqui, eu posso criar um password, no caso, aqui eu não vou fazer. Ou eu posso, e eu posso também, marcar aqui para o usuário se ele vai criar uma nova senha no próximo sign-in.

**[03:18]** Eu vou fazer isso, eu vou deixar e gerar aqui um password, e eu vou pedir para trocar aqui a senha em seguida. Dou um next, e agora, o que acontece? Eu posso adicionar aqui o usuário a um grupo, não vou fazer isso por enquanto, eu já tenho aqui um grupo administrador, a gente vai criar um outro. Eu posso copiar permissões, eu posso pegar aqui, por exemplo, o username, e copiar as permissões, pegar as policies vinculadas a esse usuário aqui, e setar nesse usuário atual que eu estou criando, ou eu posso vincular policies diretamente. E aqui embaixo você vai ver aquelas policies pré-definidas que eu te falei. Tem o Administrator Access, que tem justamente aqui a estrutura JSON, que eu comentei, que eu mostrei para você no slide.

**[04:09]** Eu posso ver aqui outras permissões, eu posso botar aqui S3, aí vai me dar S3 Full Access, se eu abrir aqui, ele dá a permissão de ações dentro da minha S3, em todos os recursos. Eu posso colocar aqui um S3 Read-Only Access, onde só vai ter acesso de leitura, e por aí vai. Eu posso refinar aqui o permissionamento através das policies. Poderia vir aqui e colocar o Administrator Access diretamente? Poderia, mas como eu disse, é ruim de gerenciar, a gente não vai fazer isso. Então, o que eu vou fazer? Eu vou dar um Next aqui, certo? E vou criar aqui o meu usuário.

**[04:55]** E aí, o que acontece aqui? Eu vou receber logo em seguida todas as informações para que esse usuário consiga acessar a minha conta. Então, eu tenho a conta dele, na verdade. Então, eu posso pegar aqui essa URL que vai dar um acesso direto para esse usuário, no caso, eu vou abrir aqui uma aba anônima. Se eu pegar essa URL, vai abrir aqui direto o terminal para que ele autentique. E aqui eu tenho o username e aqui o password que ele gerou. Eu posso pegar aqui a senha também e o usuário e baixar esse arquivo CSV aqui.

**[05:42]** E abrir aqui, vai ter todas as informações. Eu posso também mandar um e-mail com as instruções. Ele abriu aqui o meu cliente de e-mail, mas você pode fazer isso aqui, vai enviar o e-mail com todas as instruções. E aqui, no caso, eu vou autenticar. Vou pegar aqui as informações, que no caso é o Excel. Vou pegar aqui o usuário, vou pegar aqui a senha. E aí, beleza, ele vai pedir a minha senha antiga, vai pedir para eu colocar aqui a senha nova. Vou mudar aqui. E aí, beleza. Vamos lá, beleza, autenticou. Só que o que acontece?

**[06:28]** Se eu pegar aqui agora, cara, não tem permissão de nada. Eu não vou conseguir acessar aqui praticamente nada. Por quê? Porque eu não tenho permissão nenhuma. Eu não vou conseguir, se eu pegar aqui para criar, ele não vai permitir porque eu não tenho permissão. Eu não vou conseguir fazer nenhum processo, porque eu não botei nenhuma pólice vinculada a esse usuário. Certo? Então, vamos fazer o seguinte. O que eu vou fazer agora é sair aqui da criação do usuário, vou retornar aqui à listagem de usuário, e eu vou fazer o seguinte. Eu vou agora criar um user group, que é o grupo de usuário. Como eu disse, já tem aqui o administradores, mas eu vou criar aqui outro, que vai ser o administradores...

**[07:18]** Opa, administradores-fullcycle. Administradores-fullcycle. Beleza? E aí, quando eu crio o meu grupo de usuário, eu posso vincular o usuário aqui diretamente e também botar as pólices que eu quero vincular. No caso, vou botar aqui o administrator-access, que vai ser o administrador, e aqui eu crio o meu grupo. E agora sim, eu consigo ter acesso para fazer as criações dos meus serviços aqui nesse usuário. Beleza? Então, agora você já sabe como criar usuários na AWS.

**[08:09]** Mas vamos fazer o seguinte. Eu vou fazer um refresh aqui nesse carinha, e a gente vai fazer o seguinte, a gente vai entrar aqui em IAM, e eu quero mostrar aqui, para encerrar essa parte de gerenciamento de usuário, o Identity Access Manager, encerrar a explicação, porque a gente vai ver mais no decorrer aqui do curso. Mas um ponto muito importante aqui é que quando a gente começa a trabalhar com serviços de cloud, a gente tem que colocar o máximo de segurança possível. É importante você se proteger ali no caso de invasão, alguém descobrir sua senha, acessar sua conta para criar serviço, afinal, a gente está falando sobre o custo de uma empresa, quando a gente cria serviço, a gente gera custos adicionais.

**[08:59]** Então, é importante você adicionar aqui o MFA, que é o Multi-Factor Authentication, que nada mais é do que aquela autenticação secundária, onde você cria ali no seu celular, ou em tokens específicos, um múltiplo fator de autenticação, onde você vai colocar ali uma chave de segurança. Você pode colocar aqui o Authenticator App, você pode colocar um aplicativo que faça essa autenticação, você pode utilizar uma Security Key ou um próprio Hardware Token. Aqui, no caso, acredito que você, como eu, vai utilizar aqui um Authenticator App.

**[09:47]** Então, para fazer esse cadastro, você vai colocar aqui o nome do device, vou colocar aqui, device, celular, certo? E aí, vai fazer aqui todo o cadastro. Você vai ter que ter aí um software para isso, um software de autenticação específico no seu celular para fazer isso. Eu utilizo o da Microsoft. Eu vou colocar o link, tanto da Microsoft quanto do Google, aí embaixo, para você fazer caso você queira. Na verdade, eu recomendo muito que você faça. Então, eu vou colocar aí embaixo o link para você baixar o aplicativo e fazer aqui o cadastro, mas é muito tranquilo de fazer. Eu aqui não vou fazer, porque é um usuário temporário, mas faça para você garantir muito mais segurança no seu usuário, na sua conta da AWS, beleza?

**[10:40]** Bom, então agora que você já sabe como funciona o Identity and Access Manager da AWS, como gerenciar usuários, grupos e roles na AWS, vamos conhecer aqui o principal serviço que você vai utilizar aqui na AWS, que é o EC2, que são as máquinas virtuais na AWS. Esse cara é a base para a gente trabalhar com o que a gente vai fazer, que é colocar a aplicação para rodar no Cluster Kubernetes. Então, vamos começar pelo principal serviço da AWS, que é a EC2.

---

← [IAM introdução](../m03-aws/f314-m03-a08-iam-introducao.md) · [EC2 introdução](../m03-aws/f314-m03-a10-ec2-introducao.md) →
