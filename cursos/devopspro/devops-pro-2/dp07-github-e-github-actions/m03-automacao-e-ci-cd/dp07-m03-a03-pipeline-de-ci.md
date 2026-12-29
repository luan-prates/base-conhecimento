---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Automação e CI/CD"
aula: 3
titulo: "Pipeline de CI"
duracao: "08:32"
status: transcrita
conteudo_id: 889
video_id: "d2587333-c07b-482b-aa61-c5a85eeb8ac2"
temas: []
---

# Pipeline de CI

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Automação e CI/CD](dp07-m03-automacao-e-ci-cd.md)

← [Automação, Pipelines e DevOps](../m03-automacao-e-ci-cd/dp07-m03-a02-automacao-pipelines-e-devops.md) · [Pipeline de CD](../m03-automacao-e-ci-cd/dp07-m03-a04-pipeline-de-cd.md) →

## Transcrição

**[00:00]** Começando pela pipeline de CI. O que é o CI? O que é esse CI do conceito de pipeline? O conceito de CI vem de Continuous Integration, ou integração contínua. Onde eu tenho como objetivo aqui, integrar código novo, integrar um código que eu desenvolvi e um projeto já existente então a integração continua aqui nada mais é do que integração de código é pegar um código que eu tô desenvolvendo que tenha uma nova feature que tem aí uma correção de bug em produção algo desse tipo e integrar no meu projeto já existente no no que está rodando ali no meu ambiente.

**[00:45]** Normalmente, ambiente de homologação, produção e por aí vai. Pegar esse código novo e colocar no meu projeto já existente. E aí, qual vai ser o resultado da minha pipeline de CI? Da minha pipeline de integração contínua? Vai ser uma nova release, ou seja, vai ser uma nova versão desse projeto que eu estou desenvolvendo, que eu estou atuando. Eu peguei esse código novo, eu peguei esse código que eu desenvolvi e coloquei no projeto existente, gerando uma nova versão, gerando uma nova release. E aí, essa release, ela pode ser vários tipos diferentes de release. Quando a gente trabalha com projetos em .NET, por exemplo, vai ser ali uma DLL. Quando é um projeto Java, eu vou ter ali o meu já, né?

**[01:36]** Eu vou ter ali o meu compactado para executar o meu código em Node.js. Eu vou ter a imagem Docker da minha aplicação quando a gente trabalha com docker. Então, é importante entender que, pegando aqui o conceito de pipeline, pipeline de CI, deixa eu colocar aqui em português, integração contínua, eu tenho aqui, quando eu estou botando aqui, a minha integração contínua, eu vou entrar aqui com o meu código, certo? No caso vai ser o meu código novo e aqui eu vou sair com uma nova release, eu vou criar aqui uma nova versão do meu projeto então eu entro com um código novo e eu saio aqui com a release e quando a gente está falando em criação de release a gente está falando em criação da nova versão da minha aplicação o que eu tenho que fazer aqui eu tenho que garantir que esse meu código em que eu estou incorporando no meu projeto ele. E é um código que tem ali verificação de qualidade de código, onde eu executo os meus testes de unidade, o teste unitário, o teste de integração, e está tudo realmente funcionando.

**[02:59]** Eu vou fazer ali um scan, eu vou fazer uma verificação de vulnerabilidade. O objetivo da integração contínua é integrar esse código, gerar uma nova release, mas garantindo a qualidade desse novo código, dessa nova release. Então, na integração contínua, o que eu vou ter aqui? Eu vou ter todas as etapas do processo para garantir essa entrega com qualidade. processo para garantir essa entrega com qualidade então aqui normalmente eu tô montando aqui é uma uma estrutura básica não tô colocando aqui alguns elementos básicos é importante você entender que cada pipeline de CI e também de CD vai ter aí os processos da empresa vai ter ali as etapas do processo da empresa mas basicamente o que que eu vou ter aqui eu vou ter a etapa de build eu vou ter aqui também a execução de testes eu vou botar aqui do lado eu vou botar aqui alguns testes é unitários ou de unidade né testes unitários vou colocar aqui também é testes de teste de integração certo botar aqui análise de código vou botar aqui análise de código certo E aí também vou ter aqui a geração do pacote.

**[04:29]** A construção do pacote. Construção do pacote. Certo? E aí no final eu vou ter aqui a minha release. De novo, aqui é uma estrutura básica com as principais etapas. Eu vou ter também aqui análise de código, verificação de vulnerabilidade e por aí vai. Então essas etapas aqui são as mais comuns. Significa que você necessariamente vai criar sua pipeline com todas essas etapas? Não, porque depende do processo da sua empresa, do local que você está trabalhando. Se a empresa que você trabalha não tem teste unitário, você vai colocar teste unitário? Não, não tem teste unitário, não tem teste de unidade, não tem teste de integração, a gente não verifica código, não faz nada disso, você não necessariamente vai colocar ali no início.

**[05:22]** Mas é importante que você implemente a sua pipeline. Ah, Fabrício, a minha pipeline só vai ter ali o CI, só vai ter ali o build, a minha pipeline vai ser pobre assim só com essa estrutura inicial? Não tem problema. É mais importante que você comece ali com algum ponto e vai evoluindo que você não implementar pensa que se você tiver uma pipeline só com build a construção de pacotes gerando a release você já está entregando valor no seu projeto você já está entregando valor para sua equipe porque todo aquele processo manual que você tem que ir lá pegar alguém um um profissional, um tech lead, ou um profissional que vai cuidar da criação dessa nova release, para criar essa etapa toda do zero manualmente, impedindo que a galera faça um envio de código para um repositório e tendo que fazer todo esse processo, você fazendo isso automaticamente aqui com a Pipeline, você já está entregando o valor.

**[06:32]** Você já está evitando que esse profissional pare o tempo dele para fazer isso. Você já está economizando tempo do profissional e também da empresa. mas é importante o quê que você pegue todos esses conhecimentos de boas práticas de software e também implemente um processo da empresa não sei implementar e teste unitário teste de integração análise de código e tudo mais. O processo você sabe que vai trazer mais qualidade na sua entrega. E aí você, depois que implementar isso, você coloca na automação, porque aí você vai inserindo novos recursos, novas etapas na pipeline e garantindo cada vez mais qualidade.

**[07:20]** Mas o fato de não ter teste, não ter anál análise não ter nada disso hoje na sua empresa não é motivo para você não implementar a pipeline começa aí é pequeno pensando grande que aí você vai conseguir evoluir esse processo automatizando ele e trazendo todo esse valor pra você e para sua equipe então como eu disse a integ integração contínua tem como objetivo integrar um código novo em um projeto já existente. Ele começa aqui com o commit no repositório, onde é enviado esse código novo para ser incorporado no projeto já existente, passando por todas essas etapas e criando a nova release, o novo entregável do projeto, gerando qualquer tipo de release, depende da tecnologia que você está trabalhando. Mas essa aqui é a função da pipeline de integração contínua e agora vamos falar sobre a entrega contínua ou o continuous delivery ou continuous deployment, que também pode se chamar de deploy contínuo.

---

← [Automação, Pipelines e DevOps](../m03-automacao-e-ci-cd/dp07-m03-a02-automacao-pipelines-e-devops.md) · [Pipeline de CD](../m03-automacao-e-ci-cd/dp07-m03-a04-pipeline-de-cd.md) →
