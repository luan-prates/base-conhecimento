---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Reaproveitamento de Workflows"
aula: 1
titulo: "Introdução"
duracao: "05:27"
status: transcrita
conteudo_id: 925
video_id: "c3bdb6bd-9593-4859-aef6-0ea246b45152"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Reaproveitamento de Workflows](dp07-m09-reaproveitamento-de-workflows.md)

← [Execução em Concorrência](../m08-controle-de-execucao-do-workflow/dp07-m08-a12-execucao-em-concorrencia.md) · [Como usar o worflow_call](../m09-reaproveitamento-de-workflows/dp07-m09-a02-como-usar-o-worflow-call.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo, seja bem-vinda a mais esse capítulo do nosso curso de GitHub e GitHub Actions. Nesse capítulo a gente vai falar sobre reaproveitamento de pipelines. E por que esse tópico é tão importante e que merece um capítulo à parte? Porque você que cria pipelines, se há esse dico, você que cria automações, tem que pensar sempre em reaproveitamento. E eu vejo diversos profissionais hoje na área de DevOps, na área de desenvolvimento, cometerem certos erros na hora de criar suas automações. Por exemplo, deixa eu mostrar aqui. Um erro muito comum, eu estou criando aqui a minha pipeline, vou fazer aquele desenho da tubulação clássica né só com detalhe aqui mas quando a gente cria nossa pipeline a gente tem a entrada aqui opa fiz besteira aqui mas temos aqui a entrada e temos também a saída e junto aqui nesse processo nessa condução a gente tem diversas tarefas que são executadas aqui para garantir qualidade, para garantir segurança, para fazer com que a etapa seja cumprida, que a minha integração continue a ser feita e que minha entrega continue a ser feita.

**[01:17]** Mas você concorda comigo que diversas dessas etapas aqui, elas podem ser reaproveitadas em diversos projetos, que a estrutura de uma pipeline, ela acaba ali tendo a mesma carinha, vamos dizer assim, você sempre vai executar teste, você sempre vai executar verificação de segurança de imagem, você vai verificar a qualidade de código e tudo mais. E quando a gente trabalha em um ambiente corporativo, quando a gente está trabalhando em uma empresa, normalmente os projetos também seguem um template. Então acaba que a execução da pipeline é muito parecida nos projetos. E muitas vezes, quando a gente quer reaproveitar uma execução, reaproveitar uma tarefa aqui na hora de executar uma automação, o que normalmente eu vejo aí no mercado?

**[02:12]** A galera pega aqui, copia, cola, faz um Ctrl-C, Ctrl-V lá na outra pipeline e bola para frente. E isso é um erro tremendo. Por quê? Porque se você desenvolve software, você já deve saber que quando a gente copia e cola e queremos mudar o comportamento por algum motivo, sei lá, evoluir a execução da tarefa ou utilizar uma outra ferramenta, o que vai acontecer? Você vai ter que pegar essa estrutura que você copiou e colou e alterar em diversos lugares. Quando você cria aqui uma estrutura reaproveitável, onde você chama essa funcionalidade de modo centralizado, você acaba tendo um reaproveitamento melhor, uma padronização melhor e manutenção fica muito mais fácil, porque ao invés de você copiar e colar, replicar a alteração em diversos lugares diferentes, o que você vai fazer? Você vai alterar em um lugar só e ele vai ser replicado em todos os projetos.

**[03:12]** E quando a gente fala em pipelines, quando a gente fala em workflow, você pode trabalhar ainda com versionamento, você pode ter uma nova versão daquela execução, mas uma pipeline mais antiga que utiliza ali, o modo antigo pode continuar trabalhando sem problema nenhum, sem sofrer impacto nenhum. Então, é sempre muito importante pensar em reaproveitamento, para você ter ali muito mais economia na hora de desenvolver as suas pipelines, as suas automações e ter um reaproveitamento muito melhor desse fluxo. E quando a gente fala no GitHub Actions, eu tenho alguns recursos que me ajudam a criar esse reaproveitamento, a trabalhar de forma mais reaproveitável no GitHub Actions.

**[03:59]** Eu tenho o Workflow Call, que faz a chamada de um workflow específico. E eu também tenho o repository dispatch. A gente vai ver esses dois aqui nesse capítulo. Um ponto também muito importante, deixa eu voltar aqui, é o seguinte. Você não pode pensar que reaproveitamento de workflow, reaproveitamento de pipeline é a mesma coisa que criação de action. São coisas diferentes. Aqui nesse capítulo a gente vai aprender como reaproveitar o workflow. Criação de action a gente vai ver mais na frente, certo? Então pra gente começar aqui, vamos criar o nosso repositório aqui no GitHub, nosso repositório para esse capítulo. Lembrando, eu tô com aquela minha conta, o FSV Aula aula que é específica aqui para as aulas com vocês você pode criar um novo repositório como eu tô fazendo aqui ou você pode trabalhar com algum repositório que você já tenha não tem problema nenhum eu aqui no caso vou criar um novo repositório eu vou criar aqui repo reaproveitável certo? Aqui ó beleza criei aqui o meu repositório vou deixar aí como público já vou adicionar um aqui porque eu não vou utilizar mas já vou deixar aqui pra ele criar o repositório e aí beleza aqui o repositório agora eu vou ter ele aqui vazio pra começar a criar as nossas reaproveitáveis então bora lá

---

← [Execução em Concorrência](../m08-controle-de-execucao-do-workflow/dp07-m08-a12-execucao-em-concorrencia.md) · [Como usar o worflow_call](../m09-reaproveitamento-de-workflows/dp07-m09-a02-como-usar-o-worflow-call.md) →
