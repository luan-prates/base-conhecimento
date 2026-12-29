---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Fluxos de Trabalho com Git"
aula: 5
titulo: "GitHub Flow"
duracao: "07:16"
status: transcrita
conteudo_id: 884
video_id: "1c5be301-893f-4cc0-a6f4-12d969338fb5"
temas: []
---

# GitHub Flow

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Fluxos de Trabalho com Git](dp07-m02-fluxos-de-trabalho-com-git.md)

← [GitFlow na Prática](../m02-fluxos-de-trabalho-com-git/dp07-m02-a04-gitflow-na-pratica.md) · [GitHub Flow na prática](../m02-fluxos-de-trabalho-com-git/dp07-m02-a06-github-flow-na-pratica.md) →

## Transcrição

**[00:00]** Agora, vamos falar sobre o GitHub Flow. O GitHub Flow é bem mais simples do que o GitFlow, mas acaba também que ele tem ali os seus problemas que a gente vai ver aqui agora. Deixa eu voltar aqui a tela. O GitHub Flow, você percebe já que ele tem um fluxo muito diferente, ele tem ali para começar muito menos ramificações. Basicamente, o GitHub Flow trabalha com a main, que vai ser sempre a branch fixa, que vai ser o meu ambiente de produção, ou melhor, a branchman é sempre um ambiente deployável.

**[00:48]** Tem que ser sempre possível você fazer o deploy da branchman. Não necessariamente a branchman é de produção. A branchman pode ser o seu ambiente de homologação. E aí como é que você vai fazer pra colocar homologação em produção? Você vai simplesmente promover ali aquela versão. Cada aqui da ela vai ter uma versão, cê pode colocar aqui por exemplo ah deixa eu colocar aqui ó, cê pode botar aqui por exemplo aqui um ponto zero, né? Aí você vai começar a desenvolver aqui e vai colocar em homologação. E aí, beleza, no momento em que em homologação esse cara estiver ok, a gente promove o 1.0 aqui e ele vai para a produção.

**[01:41]** Então, a BranchMain aqui no GitHub Flow, ele não necessariamente é o ambiente de produção, mas ele é deployável. Ele tem que ser possível ser executado em um ambiente, certo? Não necessariamente vai ser o ambiente de produção. E aí, para criar as alterações, para criar as minhas features, para criar os meus hotfixes, as minhas correções, eu vou sempre criar aqui uma branch de change, uma branch de mudança, certo? E essa branch de mudança vai ter feature e também hotfix. Então, toda vez que você começar uma sprint, for criar um novo recurso, criar uma alteração, você vai criar uma branch de change.

**[02:28]** E aí eu, Fabrício, eu gosto de criar a branch seguindo o padrão feature barra o nome da feature. E também você pode colocar feature barra hotfix para correções. Mas eu gosto de criar separado é feature e hotfix eu gosto de botar lá branch feature barra o nome da feature e hotfix barra o nome da hotfix que eu vou fazer tá mas é isso eu não você pode pegar casos em que tenha só branch de feature não tem problema não tem certo, não tem errado. Vai mais da padronização da sua equipe e o que fica no consenso de vocês. Mas eu gosto de trabalhar dessa forma.

**[03:14]** E aí o que acontece? Toda vez que a gente vai colocar aqui esse código, essa alteração na branch principal, não é feito o merge diretamente. alteração na branch principal não é feito o merge diretamente é feito o que a gente chama de pull request que é uma solicitação de análise do código da alteração para ser colocado na branch principal é um recurso que a gente tem não só no github mas em diversas ferramentas de gerenciamento de código onde você ao invés de fazer um merge diretamente, você vai fazer o pull request, você vai fazer a solicitação aqui de inclusão desse código na branch principal. E aí, esse processo de pull request, ele vai ter ali a análise de código, vai ter um code review de alguém sênior da sua equipe, ou um tech lead, ou de mais de um, dependendo do caso, da política da empresa.

**[04:12]** Você pode criar uma pipeline, você pode criar uma automação para fazer verificação de qualidade. E aí, feita a aprovação desse pull request, o código vai para a branch principal e aí ele é deployável né então é importante que todo todo código que tiver na branch main ele tem que ser deployável certo então toda vez que eu vou executar ali um pull request eu vou solicitar um pull request esse código aí precisa estar pronto para estar em produção. E aí, normalmente, quando é aprovado o pull request, é feita aqui a execução da nossa pipeline para colocar esse cara no ambiente, criar uma nova release e tudo mais. Certo? Então, a vantagem aqui do GitHub Flow é que é uma estratégia muito simples de implementar.

**[05:01]** Cara, você tem aqui a main e você tem as alterações fazendo ali o seu pull request. Além disso, ele facilita muito o CI e CD, porque você só vai ter execução de CI e CD aqui na branch main. Você pode ter uma pipeline aqui de validação do pull request, mas basicamente o CI e CD completo, onde vai fazer a integração contínua vai fazer ali a entrega o deploy no ambiente você vai fazer aqui só na branch main, certo? e ele é muito simples de se trabalhar com times pequenos, quando você tem um time pequeno cara, é muito tranquilo, então até pra você mesmo pra você criar o hábito de trabalhar com boas práticas criar o workflow de trabalho são os seus projetos pessoais você pode fazer esse cara aqui que vai te ajudar bastante na sua organização e na sua gestão de código e também do projeto certo é uma desvantagem aqui é que a falta de uma branch aqui de desenvolvimento pode acabar levando mais bugs para a produção essa falta de separação do ambiente de desenvolvimento e o ambiente deployável ele faz com que acabe sendo possível levar mais bugs para a produção.

**[06:29]** Então, quando você trabalha com o GitHub Flow, é importante você ter as boas práticas de desenvolvimento de software. Você ter aqui as etapas de teste de unidade, você ter ali o teste de integração, você ter ali o teste funcional para você garantir que esses bugs não sejam levados para a produção, porque a falta de uma branch de desenvolvimento acaba possibilitando isso, certo? E também fica mais difícil você criar múltiplos ambientes, porque como eu tenho aqui uma branch única, deployável, criar aqui mais uma acaba fazendo com que o fluxo seja mais complexo, certo? Então esse é o GitHub Flow, certo? Então agora vamos ver na prática como esse cara funciona.

---

← [GitFlow na Prática](../m02-fluxos-de-trabalho-com-git/dp07-m02-a04-gitflow-na-pratica.md) · [GitHub Flow na prática](../m02-fluxos-de-trabalho-com-git/dp07-m02-a06-github-flow-na-pratica.md) →
