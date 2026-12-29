---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01"
aula: 2
titulo: "IAM"
duracao: "10:32"
status: transcrita
conteudo_id: 388
video_id: "ba4407bf-6f07-4c16-a415-32f01f0182b2"
temas: []
---

# IAM

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01](dp14-m07-laboratorio-handson-01.md)

← [Introdução](../m07-laboratorio-handson-01/dp14-m07-a01-introducao.md) · [VPC](../m07-laboratorio-handson-01/dp14-m07-a03-vpc.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos começar aqui a criar a nossa solução. O primeiro passo vai ser criar o grupo de usuários e também os usuários. Então a gente vai para o serviço de gerenciamento de identidade, que é o IAM. Então eu posso vir aqui, direto aqui em Service, ou vir aqui em IAM. Então vamos lá, vamos entrar aqui no nosso serviço de identidade, certo? Identity and Access Management. E vamos primeiro criar o grupo administradores. Eu tenho que criar aqui o administradores e engenheiros cloud. Se não me engano, eu já tenho esse grupo aqui criado. User Groups, já tenho aqui o administradores certo mas eu vou fazer o seguinte aqui eu vou fazer aqui junto com você eu vou renomear esse cara vou editar aqui vou botar aqui administradores aula salvar beleza ok e agora eu vou criar o grupo administradores vamos lá administradores certo aqui eu só tenho usuário que é o usuário aula que eu uso pra gravar aqui as aulas pra você e agora eu não vou vincular esse cara aqui mas eu vou adicionar as policies que esse grupo de administradores vai ter.

**[01:28]** Então, aqui no caso, para que eu consiga criar um administrador, um grupo de administradores e que todos eles tenham permissão de administração na minha conta da AWS, eu vou adicionar aqui a policy de administrator access deixa eu adicionar aqui estava aqui em cima mas saiu deixa eu botar aqui ó administrator access essa policy aqui então eu crio aqui o grupo deixa ele criar aqui ó. Criei o administradores. E agora eu também vou colocar o grupo de engenheiros cloud. Então, vou criar aqui o grupo. Botar engenheiros cloud.

**[02:16]** Opa. Cloud. E aqui, eu vou botar as policies que vão ser necessárias para criar aqui só essa solução. É o mínimo de permissão possível que eu dou para esse grupo. Então, eu vou colocar duas permissões aqui que são importantes para criar essa solução aqui com as VPCs, com os elementos da VPC de rede e também com as EC2, que vão ser aqui o EC2 full access, certo? Vou botar aqui, ó, EC2 full access. Aí eu vou dar acesso tanto para editar, excluir, visualizar, não tem problema.

**[03:02]** Eu quero que seja capaz de montar aquela solução. E também VPC Full Access. Cadê? Tá aqui, ó. Beleza. Full Access. Então, vou adicionar essas duas policies aqui no grupo de engenheiros cloud. Vem aqui, cria o grupo. Certo? Beleza? Então, eu tenho aqui, ó, engenheiros cloud e administradores e agora nós vamos criar os usuários o usuário administrador certo? o usuário Tony Stark e Natasha Romanoff então vamos ver aqui em users certo? Aqui do lado e criar esses usuários, então vem aqui vou criar, vou criar. Vou botar aqui primeiro o administrador.

**[03:49]** Vou botar aqui minúsculo, que é o username. Administrador. Faz certo que dá certo. Eu vou deixar acessar aqui o console manager, a interface. Vou criar aqui um usuário e am vou deixar criar aqui o password aleatoriamente ou poderia customizar aqui mas não vou vou botar aqui para mudar a senha assim que entrar do next aqui criei aqui o usuário administrador e agora eu vou adicionar esse cara, na verdade eu não criei, eu vou setar as permissões para adicionar ele a um grupo, poderia copiar permissões, poderia adicionar também aqui as policies diretamente, mas por que eu não vou colocar policies diretamente porque é difícil de administrar você vai acabar se perdendo nesse lance de adicionar policy diretamente no usuário conforme você vai aumentando o número de usuários você vai se perder então utiliza essa estratégia de criação de grupos que vai por mim dá bom então vem aqui ó administradores vai ser aqui esse grupo vou dar um next agora sim eu crio aqui o user ele vai gerar aqui para mim a senha né o usuário e a url de acesso eu vou fazer aqui o download do csv eu não vou utilizar aqui o administrador no caso, mas beleza. Vou baixar aqui.

**[05:26]** Vou retornar o usuário. Aqui a lista de usuários e vou criar o novo usuário aqui, que vai ser Natasha... Não sei como é que escreve aqui. Natasha Romanov. Certo? Romanov. Beleza, mesma coisa. Vou botar aqui, console. vou deixar para gerar aqui vai alterar a senha no próximo login next vai ser aqui no caso engenheiro cloud e aqui eu vou dar um create beleza download aqui do csv e agora eu vou criar o usuário Tony Stark Tony Stark, access manager usar aqui o IAM vou deixar aqui para gerar o password também mudar no próximo sign in vou dar um next vai ser aqui do grupo engenheiros cloud.

**[06:28]** E aqui eu dou um next create user. Aqui eu vou baixar também o CSV. Que esse CSV aqui eu vou usar. Vou usar o Tony Stark aqui para a gente autenticar e montar a solução. Porque se eu utilizar aqui o usuário root, não tem graça, né? Eu já sei que ele vai ter todas as permissões, eu tenho que testar, ver se vai dar certo. Então, vou usar aqui esse usuário. Deixa eu minimizar aqui primeiro, antes de mudar aqui a autenticação, vou retornar aqui, e aí vamos ver, administrador, o aula, Tony Stark, aqui a qual grupo está vinculado. Se eu botar aqui user group, ele me mostra aqui. O que houve aqui que ele não está? Ele está com esse problema aqui.

**[07:15]** Bom, será que ele não atualizou? Ah, agora atualizou aqui. Não tinha usuário vinculado, agora tem. Beleza. Então aqui eu criei os usuários e também criei os grupos de usuários com todas as policies necessárias. Vou fazer o seguinte agora. Eu vou vir aqui no Excel e vou fazer o seguinte. Vou autenticar aqui o Tony Stark. Vou pegar aqui a URL, HT HTTPS console, pananá beleza, vamos aqui vou fazer um logout, um sign out e vou pegar aqui a URL e colocar aqui direto, ele já vai entrar na tela de login, já com o meu ID da conta e aqui eu vou colocar, Tony Tony Stark que é o meu ID da conta e aqui eu vou colocar Tony Stark, que é o meu usuário.

**[08:08]** Vou colocar aqui a minha senha, que vai estar aqui, a minha senha. Deixa eu pegar aqui certinho. Vou colar aqui a senha e vou entrar. Aí aqui ele vai pedir a senha antiga, porque eu tenho que mudar a senha e vou entrar aí aqui ele vai pedir a senha antiga porque eu tenho que mudar a senha vou botar aqui uma senha fácil de utilizar certo? no caso depois eu vou deletar confirmar aqui a alteração beleza, estou agora autenticado aqui como Tony Stark para poder criar agora a nossa solução de infraestrutura na AWS. Deixa eu só conferir aqui os settings. Vou botar aqui o idioma.

**[08:58]** Vou colocar como inglês. Você pode colocar o que você quiser, como padrão. E a região padrão vou colocar aqui direto norte da Virgínia porque como eu disse eu vou utilizar aqui o norte da Virgínia mas como eu falei nas aulas eu vou definir porque ela é mais barata que o laboratório vai fazer com que eu gaste menos no seu caso se você quiser trabalhar com ambiente de produção aqui no Brasil você vai colocar com ambiente de produção aqui no Brasil, você vai colocar região, provavelmente, aqui do Brasil. Um ponto legal também é que você pode mudar essa visualização. Vou, inclusive, mudar aqui também. Você pode colocar aqui o visual como dark ou o light, que é tudo em branco aqui. Ou botar como default o browser como o meu tema já é todo aqui escuro, dark por conta da, eu, putz, achar melhor por conta da luz aqui, o excesso e tal, eu vou deixar aqui como default e já vai colocar como o dark, você pode deixar aqui como light, como dark eu vou colocar aqui como dark porque aqui no caso por conta da, até da transmissão do vídeo aqui, fica melhor de enxergar.

**[10:09]** Beleza? Então, vou botar aqui, salvar aqui as configurações. Está aqui já configuradinho com mais ou menos o perfil que eu utilizo aqui da interface web da AWS. Então, agora, vamos começar a montar essa nossa solução aqui de infraestrutura, começando pela VPC.

---

← [Introdução](../m07-laboratorio-handson-01/dp14-m07-a01-introducao.md) · [VPC](../m07-laboratorio-handson-01/dp14-m07-a03-vpc.md) →
