---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Repositório Local e Remoto"
aula: 1
titulo: "Introdução"
duracao: "06:43"
status: transcrita
conteudo_id: 33
video_id: "d0c34b52-eba4-4e64-a2c8-344deb570ac0"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Repositório Local e Remoto](dp04-m05-repositorio-local-e-remoto.md)

← [Git tag](../m04-branches/dp04-m04-a06-git-tag.md) · [Criando seu repositório no GitHub](../m05-repositorio-local-e-remoto/dp04-m05-a02-criando-seu-repositorio-no-github.md) →

## Transcrição

**[00:00]** Bom, então agora a gente já consegue trabalhar versionando o código utilizando o repositório Git. Só que até agora nós trabalhamos com o repositório local, na nossa máquina. Certo? Então, dessa forma, eu não consigo trabalhar de forma colaborativa. Por quê? Imagina que você tem você desenvolvendo ali, mexendo no código, e tem um outro profissional, uma outra pessoa da sua equipe que quer trabalhar também nesse mesmo repositório. Só que aí está local na sua máquina, o que você vai fazer? Você vai pegar esse repositório, compactar e mandar para ele? Não. Voltamos ao mesmo problema de pasta, pasta versão 1, versão 2, versão 3, versão final, versão whatever, não é a forma profissional de atuar de forma colaborativa com repositórios Git.

**[00:49]** Para trabalhar colaborativamente, e não só colaborativamente, mas para que você tenha a garantia de que você não vai perder esse repositório, porque sempre acontece problema na máquina, um HD queima, enfim, dá algum problema, eu preciso inserir um repositório remoto para trabalhar com o versionamento dos meus arquivos com Git. Vai funcionar da seguinte forma. Eu tenho aqui o meu repositório na nuvem. Vou botar aqui repoGit. Eu vou ter o meu repositório só que de forma remota, e sempre que eu quiser trabalhar com repositório, eu vou vir aqui, vou botar aqui dev, e vou botar aqui um azulzinho para ficar melhor, para ilustrar melhor. E aqui o dev vai trabalhar acessando esse servidor, esse repositório Git de forma remota.

**[01:51]** Na verdade, você não vai acessar os arquivos diretamente do repositório remoto. O que você vai fazer? Você vai fazer o que a gente chama de clone. Você vai fazer aqui um clone do seu repositório remoto. Vai trabalhar ali, fazer as alterações local na sua máquina e depois que você concluir todo o trabalho, você vai vir aqui no repositório e vai fazer um push. Então quando você trabalha com repositório Git remoto, você tem esse conceito do clone do push e também um outro conceito que é o pool que nada mais é do que você pegar atualizações no seu servidor remoto alguém digamos que aconteceu o seguinte algum outro profissional da sua equipe fez alterações de código também, deixa eu botar aqui uma outra cor, fez aqui alterações de código também, subiu essas alterações, fez aqui um push com as alterações e você vai fazer esse pull para pegar as alterações que ele fez, certo? Então, essa forma, esse aqui é o fluxo básico para você trabalhar com repositórios remotos, você vai ter acesso ao repositório, vai fazer um clone, fazer uma cópia desse repositório para a sua máquina local, vai fazer as suas alterações criar mais código, criar mais branch vai subir isso com o Git Push e depois você vai também utilizar o Git Pull para pegar as alterações, as atualizações de outros membros da sua equipe.

**[03:29]** E esse membro da sua equipe também vai ter um clone, uma cópia desse repositório localmente para poder fazer o mesmo processo. Então dessa forma você consegue trabalhar colaborativamente sem travar o uso de um determinado arquivo, utilizando o conceito de repositório remoto. E também, se der algum problema na sua máquina, queimou um HD, rolou um caos, você perdeu o seu repositório local, não tem problema, ele está lá remotamente. Claro que se você fez alguma alteração ali e não subiu, você vai perder. Então, por isso também é uma boa prática você fazer alterações pequenas e sempre subir o código para o repositório remoto, fazendo o commit e depois fazendo o git push. A gente vai fazer isso mais para frente, mas o processo é exatamente esse.

**[04:27]** Aqui no curso, na formação DevOps Pro, nós vamos ver o GitHub. O GitHub, ele é um dos principais serviços, eu diria que até que ele é o maior serviço de repositório remoto hoje no mercado ele é ele pertence a Microsoft ok e ele possui outros serviços além do GitHub do versionamento de repositórios você também tem o GitHub Actions que é para criação de pipelines CICD para toda a parte de automação você tem o code space que é para codificação online tem agora o serviço GitHubilot, que é um serviço para você codificar e ir utilizando elementos de inteligência artificial, que auxilia você no desenvolvimento.

**[05:15]** E também tem uma parte de gerenciamento de projeto. O GitHub é uma solução bem completa para quem quer desenvolver software, quer utilizar para gerenciar algum projeto, quer ajudar para auxiliar na codificação também e na automação. Mas o principal serviço que é utilizado no GitHub, sem dúvida, é a utilização de repositório Git remoto. Ele não é a única opção no mercado, existem outras opções no mercado, como por exemplo o GitLab, no mercado existem outras opções no mercado como por exemplo GitLab que é uma outra solução de repositório que também tem a parte de gerenciamento de projeto parte de automação bastante utilizado também no mercado tá cada vez mais ganhando espaço tem o Bitbucket também já trabalhei com ele mas ele hoje ele já não tem mais tanto espaço assim no. Eu não vejo mais tantas empresas, tantos locais adotando o Bitbucket.

**[06:10]** Eu vejo mais adoção mesmo do GitHub e do GitLab. E você pode também criar o seu repositório remoto em ambiente on-premise. Existem várias soluções hoje no mercado para você criar uma estrutura de repositórios Git remoto em um servidor on-premise, no seu ambiente bare metal. Mas hoje, aqui na formação, nós vamos ver o GitHub. Então, os próximos passos agora é mostrar como trabalhar remotamente com o GitHub. Vamos lá!

---

← [Git tag](../m04-branches/dp04-m04-a06-git-tag.md) · [Criando seu repositório no GitHub](../m05-repositorio-local-e-remoto/dp04-m05-a02-criando-seu-repositorio-no-github.md) →
