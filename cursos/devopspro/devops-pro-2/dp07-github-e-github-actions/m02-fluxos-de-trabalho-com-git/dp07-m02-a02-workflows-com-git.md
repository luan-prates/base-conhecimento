---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Fluxos de Trabalho com Git"
aula: 2
titulo: "Workflows com Git"
duracao: "06:12"
status: transcrita
conteudo_id: 881
video_id: "73c56f7a-c2e2-4af0-b190-f21d4023ddb8"
temas: []
---

# Workflows com Git

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Fluxos de Trabalho com Git](dp07-m02-fluxos-de-trabalho-com-git.md)

← [Introdução](../m02-fluxos-de-trabalho-com-git/dp07-m02-a01-introducao.md) · [GitFlow](../m02-fluxos-de-trabalho-com-git/dp07-m02-a03-gitflow.md) →

## Transcrição

**[00:00]** Quando a gente trabalha com o workflow, com o fluxo de trabalho no Git, é importante entender alguns conceitos básicos. Então, aqui eu quero revisar esses conceitos básicos com você. Eu não vou entrar a fundo aqui em Git, gerenciamento de branch, criação de branch, nada disso, porque tem um módulo dedicado a isso, que é o módulo de Git, onde eu te ensino os fundamentos de Git. Se você tiver alguma dúulo dedicado a isso, que é o módulo de Git, onde eu te ensino os fundamentos de Git. Se você tiver alguma dúvida em relação a isso, volta lá no nosso módulo, no nosso curso de Git, para você entender melhor como trabalhar, certo? Mas aqui eu quero revisar alguns conceitos básicos com você, certo? Primeiro é o conceito de commit. Quando a gente trabalha com commit, a gente está criando um marco na linha do tempo do nosso repositório, como se a gente estivesse criando um snapshot de uma máquina virtual.

**[00:53]** Então, toda vez que eu quero versionar um momento do meu repositório, com aquelas alterações com o estado atual do meu repositório, como estão os arquivos nesse momento, eu vou criar um commit. Então, toda vez que eu crio um commit, eu crio um marco na linha do tempo do meu repositório. Esse cara é fundamental quando a gente quer trabalhar versionando os nossos códigos no nosso repositório. Porque toda vez que eu quero criar uma nova versão, eu vou criar um commit. Não necessariamente uma nova versão, um commit, ele vai ser um entregável. E pode ser algum momento que eu parei de trabalhar, que eu parei ali o que eu estou fazendo, eu quero fazer um commit para manter aquele estado ali, para depois voltar a trabalhar, ou poder voltar ali, alguma alteração, fazer um teste ali, fazer uma POC, eu crio esse marco na linha do tempo no meu repositório, Git fazendo um commit.

**[01:49]** Beleza. Outro conceito também é o conceito de branch. O branch é uma ramificação no meu repositório. É como se eu estivesse criando uma linha do tempo alternativa. Esse cara é muito utilizado principalmente quando a gente trabalha de forma colaborativa, porque normalmente quando a gente vai criar uma nova feature, quando a gente vai corrigir um bug, a gente cria uma branch, a gente cria uma ramificação na branch principal, na linha do tempo principal do nosso repositório para poder trabalhar. E aí depois a gente faz o merge. A gente pega essa linha do tempo e junta com a linha do tempo principal. Eu estou falando aqui linha do tempo, mas é a ramificação do nosso repositório.

**[02:36]** A gente vai ver mais detalhes aqui quando a gente falar em workflow e tem lá no nosso módulo de Git também. Então, em relação a isso, a gente está só revisando aqui o conteúdo, certo? Bom, legal. Então, eu tenho o merge, que vai fazer essa junção, onde eu vou pegar uma branch e vou juntar com a outra. Eu tenho o cherry pick, onde eu pego ali as alterações de arquivo de um commit específico que está em outra branch e pego só ele, eu não junto a minha linha do tempo toda, eu só pego as alterações de um comitê específico. Eu tenho ali o rebase, que ele também faz ali meio que uma junção da minha branch, mas ele faz de uma forma meio que desorganizada em relação ao merge. E eu tenho também o conceito de repositório remoto onde eu trabalho com um repositório git que está remotamente em algum servidor algum serviço de repositório git como o próprio github certo e pra isso quando eu quero trabalhar com um repositório remoto, eu vou fazer uma cópia, eu vou fazer um clone desse meu repositório remoto e vou trabalhar localmente enviando as alterações para esse meu repositório remoto.

**[03:52]** É assim que eu trabalho de forma colaborativa com o Git e também, consequentemente, com o GitHub. Quando eu trabalho com esse padrão. Esses são os conceitos básicos que você precisa entender para trabalhar com o Git. De novo, todo esse conteúdo detalhado, fazendo na prática, tem no nosso módulo de gerenciamento de código com Git e GitHub. Se você tiver uma dúvida ainda em relação a esses conceitos básicos, vai lá, assiste as aulas e depois você volta, beleza? Bom, como eu disse, esses são os conceitos básicos, vai lá, assiste as aulas e depois você volta, beleza? Bom, como eu disse, esses são os conceitos básicos. Agora, vamos avançar um pouquinho mais no que a gente vai fazer. Como eu disse antes, toda vez que a gente vai trabalhar sozinho num projeto, não tem problema nenhum a gente trabalhar sem uma ordem, sem uma organização. Mas, quando a gente trabalha tendo vários membros da nossa equipe, é preciso ter uma organização, ter um fluxo de trabalho.

**[04:53]** Até para você ter uma padronização no desenvolvimento e conseguir automatizar. E aí, para isso, eu tenho alguns workflows bem conhecidos no mercado. Eu tenho o GitFlow, que a gente vai ver aqui hoje. A gente vai ver o GitHubFlow, que a gente também vai ver aqui hoje também. Tem o GitLabFlow, tem o TrunkBased. Eu tenho o ForkingWorkflow. Tem diversos fluxos de trabalho para você organizar o desenvolvimento e a gestão do seu código. Aqui, a gente vai utilizar os dois principais do mercado. A gente vai aprender sobre o Git Flow e o Git Hub Flow, que são os mais adotados. Não necessariamente você precisa seguir um workflow à risca, by the book, como a gente vai ver aqui. Você pode pegar a ideia deles e implementar conforme a necessidade do seu projeto ou da sua empresa.

**[05:47]** Eu, por exemplo, gosto de fazer uma combinação do GitFlow com o GitHub Flow. Você pode fazer, você pode seguir a risca, tudo depende do seu conhecimento em gestão de código, da sua equipe e o grau de maturidade da empresa. da sua equipe e o grau de maturidade da empresa. Aqui é uma receita para você ter uma ideia, um template para você

---

← [Introdução](../m02-fluxos-de-trabalho-com-git/dp07-m02-a01-introducao.md) · [GitFlow](../m02-fluxos-de-trabalho-com-git/dp07-m02-a03-gitflow.md) →
