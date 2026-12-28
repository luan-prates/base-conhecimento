---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Github Actions na Prática"
aula: 1
titulo: "Introdução"
duracao: "09:26"
status: transcrita
conteudo_id: 18941
video_id: "bde03b60-beab-4f09-97d3-0a5d6426f911"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Github Actions na Prática](f425-m02-github-actions-na-pratica.md)

← [Introdução](../m01-conceitos-basicos/f425-m01-a01-introducao.md) · [Conceitos Workflow](../m02-github-actions-na-pratica/f425-m02-a02-conceitos-workflow.md) →

## Transcrição

**[00:00]** Bom, e agora a gente vai entrar no nosso módulo 2, no nosso treinamento, né? E o que a gente vai ver nesse módulo? Antes, só recapitular rapidinho. No nosso módulo 1, a gente aprendeu os principais conceitos. E o que motivou a criação desse conceito de CI e CD? O que é Continuous Integration? A diferença entre Continuous Deployment e Continuous Delivery? O que tudo isso significa junto, que é a nossa pipeline, o nosso fluxo. Isso foi toda a teoria, a base do que a gente vai aprender daqui para frente. E agora, a ferramenta que a gente vai usar para orquestrar a nossa pipeline, para gerenciar cada etapa do nosso fluxo, é o GitHub Actions. E a gente vai entrar na prática agora.

**[00:51]** Bom, e quais são os objetivos do nosso módulo? O que a gente quer aprender nesse módulo? Então, quais são os objetivos desse módulo? Esse é o módulo mais prático. Então, a gente vai entender o vocabulário do GitHub Actions, a gente vai entender o que é cada componente, como chama, o que eles fazem, quais são os objetivos deles. Depois disso, que a gente entender esse vocabulário novo para a gente nesse ecossistema de CI e CD, a gente vai criar o nosso primeiro workflow de Continuous Integration. Então a gente vai lá subir um arquivo, o nosso famoso Hello World, que a gente faz em toda aplicação quando a gente começa a aprender uma tecnologia nova. Depois disso, a gente vai começar a criar um novo workflow.

**[01:37]** E esse workflow a gente vai ter um objetivo bem simples, que é fazer o build e o teste de uma app Spring através do Maven. E aí a gente vai ver lá na pipeline como que ele executa cada step. A gente vai ler essa execução dentro lá da aba Actions do nosso GitHub. E também a gente vai dar uma introdução em alguns tópicos mais avançados, que vai ser o nosso tempero. E por último, a gente vai dar um overview sobre alguns tópicos mais avançados, que é, por exemplo, o tópico de cache. E o que é essa ferramenta que a gente vai utilizar para automatizar o nosso fluxo? É o GitHub Actions. O que é o GitHub Actions? Essa é uma plataforma nativa do GitHub, criada para provisionar... a nossa esteira de CI e CD.

**[02:28]** Então foi uma ferramenta que o pessoal do GitHub criou para poder fazer toda essa parte de esteira, para fazer essa automação do código. E o que é o GitHub Actions? O GitHub Actions é uma ferramenta de CI e CD nativa do GitHub. Então ela é feita dentro do nosso repositório. Lá a gente vai criar um arquivo chamado workflow.yaml. E esse arquivo vai conter todos os steps que a gente precisa, toda a nossa automação, tudo que a gente quer que a nossa pipeline execute. O GitHub é responsável por provisionar uma máquina virtual dentro lá do nosso GitHub. Da nossa conta, do nosso repositório. E essa máquina é responsável por baixar o nosso código, fazer o build conforme as instruções que a gente tem e executar os testes.

**[03:22]** Em alguns casos também, ela também é responsável por fazer o deploy nos servidores. Isso é tudo que a gente faz através do nosso repositório. E quais são as vantagens que a gente tem de rodar isso dentro do GitHub? É porque essa automação do workflow fica salva junto com o nosso código. O que isso significa é que quando a gente precisa atualizar alguma coisa dentro do nosso workflow, a gente pode atualizar dentro do... próprio repositório que faz o deploy da aplicação. Então, isso garante que sempre que a gente atualizar o código, a gente vai estar com a pipeline atualizada. E como que está essa estrutura do GitHub Actions? Como que ele foi concebido? Como que ele está estruturado? Então, a gente já falou de alguns pontos lá no nosso módulo introdutório, que é o evento, evento ou trigger. O que é esse evento ou trigger?

**[04:14]** É o responsável por fazer o start do nosso workflow. Ele é o evento que é responsável por inicializar o nosso workflow. E esse evento pode ser de vários tipos. Por exemplo, ele pode ser um push, que assim que a gente faz um push lá no nosso Git, ele já inicia o workflow. Ele pode ser a partir de um PR. Quando a gente trabalha em equipes multi, ele pode ser também um PR, um pull request. Às vezes a gente está trabalhando em um time com várias pessoas de várias senioridades e às vezes a gente precisa ter etapas de validação do nosso código. A gente pode colocar dentro do nosso fluxo etapas que exigem um code review. Então, quando a gente cria um novo PR, ele dispara o fluxo, faz o build da aplicação, cria os testes e depois disso a gente fica lá aguardando a aprovação.

**[05:11]** Que a gente já conversou sobre isso no módulo anterior, para poder seguir o nosso workflow. E o que é o workflow? O workflow é um fluxo de trabalho. E nesse fluxo de trabalho, a gente vai colocar cada passo que a gente quer que ele execute dentro da nossa aplicação. Então, se a gente quer que a nossa aplicação faça um build, se a gente quer que ela faça um teste, às vezes a gente precisa... Em algumas aplicações de grande porte, a gente precisa validar a segurança também, que muitas vezes é uma parte negligenciada. Aplicações que exigem que a gente tenha um alto volume de acesso, também a gente pode criar um teste de performance. Às vezes a gente pode criar um teste integrado e tudo isso vai estar dentro do nosso workflow, separado lá por cada passo.

**[05:59]** E dentro do nosso workflow, a gente tem os jobs. O que são esses jobs? Nos jobs, a gente define as máquinas, a gente define a infraestrutura que vai rodar aquele nosso código. Então, por exemplo, a gente pode definir se vai ser uma máquina Linux, se vai ser um Mac, se vai ser um Windows. E o que é composto pelo nosso workflow? Bom, dentro do nosso workflow, A gente tem os jobs. Os jobs são os ambientes de execução que a gente quer que sejam executados. Os nossos jobs, ele isola o ambiente que a gente quer que execute aquele código ou execute as etapas que a gente quer que tenham dentro do nosso código. Ele é responsável por isolar em um ambiente, isolar em uma camada, alguns steps de execução. Então, por exemplo, a gente quer que em um determinado job, execute apenas os testes de segurança, em outro job a gente pode criar os testes unitários, a gente pode criar um outro job só para teste integrado, e cada job ele vai isolar um ambiente, isolar os steps de acordo com o ambiente que a gente quer que ele tenha.

**[07:15]** Ou pode ser uma máquina Linux, ou pode ser uma máquina Windows, ou um macOS. E o que são os steps? Os steps são... cada passo que a gente quer que o job execute. Então, por exemplo, a gente pode ter um step de build, a gente pode ter um step de checkout da aplicação, onde a gente baixa os arquivos, a gente pode ter steps para fazer o build de imagens Docker, que é um tópico também que a gente vai ver mais para frente, a gente pode ter steps, como eu já falei, de segurança. Essa é a menor unidade, é realmente o... Cada passo que a gente quer que o nosso fluxo execute. E o que é uma action? A action é realmente a ação que aquele step vai executar.

**[08:03]** E essa action é realmente responsável pela menor unidade dentro do nosso workflow. Um job, por exemplo, pode ter vários steps. Mas a action, ela realmente é uma ação executável. Então ela é uma única ação que a gente executa. Então, por exemplo, a gente pode ter ação de build, a gente tem ação de teste, a gente pode ter uma ação de validação de segurança, de coverage do nosso código. Esses são os tipos de ação que a gente pode ter. E esses blocos são totalmente reutilizáveis. Como a gente vai ver mais para frente na parte prática, a gente já tem uma lista que foi criada, pelo GitHub com várias ações que a gente pode reutilizar. Então, ação de baixar o código, ação de teste e todas essas actions estão dentro do nosso marketplace do GitHub.

**[09:03]** E o runner? O que é o runner? O runner é a máquina que a gente quer que execute o nosso código. E esse runner a gente define dentro do nosso job. E essas são as seis peças fundamentais que a gente tem que saber, que a gente tem que gravar, que a gente sempre vai usar quando a gente for criar um workflow, quando a gente vai criar uma nova pipeline.

---

← [Introdução](../m01-conceitos-basicos/f425-m01-a01-introducao.md) · [Conceitos Workflow](../m02-github-actions-na-pratica/f425-m02-a02-conceitos-workflow.md) →
