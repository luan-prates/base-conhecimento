---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Reaproveitamento de Workflows"
aula: 2
titulo: "Como usar o worflow_call"
duracao: "15:51"
status: transcrita
conteudo_id: 926
video_id: "08928a23-47a8-47fe-bb0f-e445e73593ed"
temas: []
---

# Como usar o worflow_call

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Reaproveitamento de Workflows](dp07-m09-reaproveitamento-de-workflows.md)

← [Introdução](../m09-reaproveitamento-de-workflows/dp07-m09-a01-introducao.md) · [Worflow_call com parâmetros de input](../m09-reaproveitamento-de-workflows/dp07-m09-a03-worflow-call-com-parametros-de-input.md) →

## Conteúdo

Código Inicial:

```yaml
name: CI/CD Fake
on:
    workflow_dispatch:
jobs:
    CI:
        runs-on: ubuntu-latest
        steps:
            - name: Build de Imagem Docker
              run: echo "Execução do comando de docker build"
            - name: Execução de Testes de Software
              run: echo "Aqui eu executo o teste de software"
            - name: Publicando a Release
              run: echo "Publicação da Relase final"
    CD:
        runs-on: ubuntu-latest
        needs: [CI]
        steps:
            - name: Deploy no ambiente
              run: echo "Executando o deploy no ambiente de desenvolvimento"
```

## Transcrição

**[00:00]** Vamos começar entendendo como trabalhar com o Workflow Call. O Workflow Call é uma trigger do GitHub Actions, onde você vai definir ali no seu workflow. E com ele você vai conseguir declarar que aquele workflow pode ser executado por um outro workflow. Ou seja, vai ser um workflow chamando um workflow. Muito parecido com o que nós fazemos com métodos ou funções em programação então aqui basicamente eu estou pegando um workflow e ao invés de copiar e colar esse workflow eu estou criando ele como se fosse uma função e eu vou poder chamar ele com parâmetros e tudo mais então vamos ver aqui na prática como fazer isso eu vou compartilhar aqui a tela. E eu tenho aqui uma estrutura inicial de workflow.

**[00:48]** Eu vou deixar aí embaixo na plataforma para você pegar esse mesmo workflow aqui, simplesmente copiar e colar aqui no nosso repositório. Eu vou criar aqui uma nova action e eu vou colocar aqui esse workflow. Beleza? Aqui eu estou simulando uma pipeline CI e CD, botei aqui, CI e CD fake, aí eu botei CI e aqui o CD e simplesmente eu coloquei alguns comandos eco para ele printar aqui algumas actions para mim na execução. Pô Fabrício, mas eu quero ver uma parada prática e tal, Calma, eu quero que você agora entenda os conceitos. Eu quero que você entenda como estruturar aqui a pipeline, como executar a chamada com o workflow call. Depois a gente com certeza vai fazer isso na prática. Mas calma, quero que você se prenda agora no conceito, como estruturar. Então eu vou ver aqui vou fazer um commit e é claro ele vai vir aqui e vai disparar aqui a minha action ou melhor ele não vai disparar action por quê porque eu coloquei ele como workflow dispatch deixa eu até abrir aqui é o fonte para ficar melhor da gente visualizar e como eu não coloquei aqui o evento de push não coloquei aqui a trilha de push ele não disparou mas a gente vai executar ele manualmente aqui deixa eu voltar aqui ó beleza workflow dispatch então ele não executou por conta disso vamos voltar aqui para o repositório e eu vou vir aqui em actions e eu vou executar aqui o ci e CD fake. Como eu disse, ele vai simplesmente executar as etapas que seriam de um CI e CD,

**[02:29]** para a gente poder visualizar aqui o comportamento. Aqui, basicamente, a mesma coisa que a gente já fez aqui várias vezes, o CI, depois eu vou ter aqui o CD, e aqui eu tenho as etapas de execução. Aqui já terminou. Como se eu estivesse criando aqui uma imagem, executando teste de software, publicando aqui a release, como se eu estivesse fazendo ali um push no repositório Docker, e o CD aqui fazendo o deploy no ambiente. Poderia ser um ambiente Kubernetes, poderia ser um ambiente Cloud, algum serviço de Cloud gerenciado, tanto faz. Aqui, estou simulando. Todo o meu comportamento, toda a minha pipeline aqui, tanto o CI quanto o CD, eu estou com ele no mesmo workflow.

**[03:15]** Agora, vamos imaginar o seguinte. Puts, cara, eu quero reaproveitar aqui o processo de CD. Eu quero criar ele de forma reaproveitável. Por quê? o processo de cd, eu quero criar ele de forma reaproveitável, porque eu posso querer fazer aqui o deploy em diversos ambientes diferentes, eu posso querer fazer o deploy da minha imagem nesse momento no ambiente de homologação e depois eu quero fazer o mesmo deploy no ambiente de produção, é claro que não vai ser o mesmo ambiente eu vou utilizar parâmetros diferentes mas o modo de fazer o jeitão de fazer aí o meu de ploy é o mesmo eu vou pegar no manifesto vou pegar uma imagem e vou executar no cluster kubernetes então eu vou estar executando as mesmas etapas aí vou pegar isso aqui copiar e colar botar cd homolog cd prod, não, não vou fazer isso eu vou criar isso de forma reaproveitável, depois a gente vai ver como setar ambientes diferentes e tal nos próximos capítulos mas agora o objetivo é tornar isso aqui reaproveitável então o que eu vou fazer aqui, eu vou criar um outro workflow só para o meu processo de cd então vamos ver aqui.

**[04:26]** Eu vou vir aqui no meu código, certo? E para fazer isso, vou criar aqui um novo arquivo YAML dentro do diretório workflows. De novo, é importante que todos os seus workflows estejam dentro desse diretório workflows. Então, eu vou criar aqui um cd.yaml. Vou botar aqui yaml. Poderia ser o yaml, sem problema nenhum. Yaml, né? E agora, eu vou só declarar aqui a parte inicial, colocando aqui o name como deploy fake. Vou botar aqui deploy fake, para a gente simular aqui o processo como deploy fake, vou botar aqui deploy fake, pra gente simular aqui o processo de deploy, vou botar aqui a minha triga. Como eu quero trabalhar de forma reaproveitável aqui com esse meu workflow de deploy, eu não vou utilizar o workflow dispatch, esse cara aqui eu não posso utilizar, por quê?

**[05:23]** Porque ele espera que eu execute ele manualmente, que eu vá lá, faça um de um clique e passe os parâmetros e ele faça ali a execução. Também não posso colocar o de push, porque se eu colocar o push, assim que eu fizer o do código, ele vai disparar. E aí, se eu tiver isso também na minha pipeline de CI, ele vai disparar o CI se eu tiver isso também na minha pipeline de CI ele vai disparar o CI e o CD ao mesmo tempo, porque ele vai disparar os dois workflows independentemente, porque os dois são workflows diferentes, eu não quero isso. Então para isso eu vou utilizar aqui o workflow call, para fazer a chamada aqui para o meu workflow, certo? chamada aqui pro meu workflow, certo? E agora, depois disso, eu vou colocar aqui a minha estrutura de jobs. Pô, Fabrício, é só colocar aqui o workflow call?

**[06:12]** É, tem mais alguns detalhes, a gente vai ver, mas você vai ver que simplesmente colocando aqui o workflow call, ele já vai funcionar. Então, vou pegar aqui a declaração de jobs e a declaração do job vai ser aqui a mesma coisa mesmo estrutura aqui do cd então eu vou pegar esse cara vou recortar porque eu já não vou usar mais ele aqui e eu vou colar ele aqui nos meus jobs eu só vou alterar aqui de cd eu vou colocar aqui no caso deploy, deploy kubernetes, porque agora eu tô fazendo aqui o deploy no kubernetes, ele não é simplesmente aqui mais a minha estrutura de CD ele só vai fazer ali o deploy, então eu vou deixa eu ver aqui o que que aconteceu Deixa eu ver aqui o que tem de errado.

**[07:07]** Jobs, workflow call. Deixa eu ver mais o que contém. Ah, tá. Aqui no caso tem o needs. Eu trouxe o needs também. Então, eu tirei aqui o needs, porque eu já não dependo mais de outro job. Porque ele estava aqui e eu tirei. Não vai me depender mais do CI, então é isso, tão simples quanto isso, eu vou pegar aqui agora e vou fazer aqui o meu commit no cd, vou adicionar ele aqui e vou botar aqui criação do workflow de deploy, tão simples quanto isso, subo aqui meu código, beleza, já tá aqui criado agora tem um ponto, eu alterei aqui o meu workflow para fazer aqui o reaproveitamento mas agora ficou um buraco aqui no meu CI e CD fake, por quê?

**[08:08]** porque o meu CD foi embora eu não tenho mais aqui o CD mas eu ainda vou manter aqui o meu continuous delivery, a única diferença vai ser que agora eu vou chamar o workflow de deploy então agora eu vou botar aqui mais ou menos a mesma coisa que tinha antes mas repara que eu não tenho mais aqui o runs on eu não tenho aqui mais a configuração do meu agente de execução porque o agente de execução do workflow tá aqui ó tá aqui no Ubuntu latest esse cara aqui é que eu preciso ter a definição de ambiente porque esse cara agora ele é reaproveitável e tem que ser aí totalmente independente do meu principal então aqui eu só vou botar novamente o job que ele depende do DCI para não executar em paralelo e agora eu vou chamar esse meu workflow aqui de deploy. Então, para isso, eu vou utilizar aqui o use, ou seja, eu estou utilizando um outro workflow. É bem parecido, inclusive, a sintaxe aqui com o da action. Eu tenho aqui o use também, caso eu quisesse colocar aqui.

**[09:29]** No caso, deixa eu comentar aqui que ele vai habilitar. Poderia colocar aqui o use da action, é mais ou menos ali parecido. Mas é parecido, não é igual. Eu não vou chamar aqui uma action diretamente, eu vou chamar um workflow. E aí como é que eu faço para declarar aqui qual workflow que eu vou chamar? Eu preciso colocar aqui o caminho dele, ou seja, eu preciso colocar o URL aqui do meu repositório. No caso eu posso aproveitar aqui, fsvaula repo reaproveitável, certo? E colocar aqui direto o meu arquivo do workflow. No caso ele está em .github, .github, barra workflows, barra, no caso vai ser o cd.yaml.

**[10:22]** E aqui é um ponto muito importante, aqui eu apontei para qual o arquivo do meu workflow. Agora, eu preciso colocar aqui também, em seguida, qual a branch que eu vou utilizar. Lembra que eu falei que eu posso criar o reaproveitamento do meu workflow e também executar ele de forma versionada, onde eu tenho uma pipeline mais antiga, que utiliza um workflow mais antigo, e eu vou ter uma pipeline nova, utilizando uma nova versão. Dessa forma aqui, quando eu defino qual versão do workflow que eu vou utilizar, eu não tenho problema nenhum aqui em relação à compatibilidade. Você pode utilizar aqui a branch, você pode utilizar uma tag, caso você tenha criado uma tag, ou você pode também colocar o código hash do commit, que aí vai funcionar da mesma forma aqui.

**[11:13]** Beleza? Fabrício, acabou só isso? É só isso, cara. Olha como é que é fácil criar aqui o seu reaproveitamento. É claro que tem muito mais coisa que a gente vai ver aqui mas olha é simples não tem muito mistério então agora eu vou vir aqui vou adicionando vou botar aqui alteração no CI meus comentários são ótimos não façam isso em produção no ambiente de vocês. Agora eu fiz aqui o commit, se a gente reparar aqui agora na minha action, olha lá, mudou, eu tenho aqui um CICD fake e eu tenho agora o meu deploy fake, que é o meu workflow de deploy. Se eu olhar aqui no deploy fake, não tenho como executar ele, não tenho como chamar ele aqui porque a minha Trigger é o workflow call ou seja ele espera ser chamado por um outro workflow mas se eu vir aqui se ICD eu posso agora chamar aqui o meu run workflow e ele vai executar aqui da mesma forma ou deveria né deixa eu ver o que que aconteceu deixa eu ver aqui ele não achou deixa eu ver aqui o que que aconteceu ele não achou e a a putz faz certo dá certo né deixa eu ver aqui que eu fiz a aqui ó força do hábito eu coloquei o ar daí no caso aqui eu tinha tirado, botei o YMR vamos botar aqui, faz certo que dá certo erro, vamos botar dessa forma

**[12:54]** mas vamos fazer aqui o commit de novo e aí vai funcionar vamos ver aqui, actions, beleza se ICD fake, ok vamos executar, run ele. Vamos executar. Run. Ele vai agora executar aqui de novo. Beleza? Agora vem aqui em Actions. Ok. CICD fake, beleza. Ele está aqui executando. Vamos ver aqui. Ele agora está executando aqui de novo. Já executou o CI. E agora ele tá executando aqui de novo já executou o CI e agora ele tá executando o CID mas repara olha só que legal repara aqui o formato da execução ele criou aqui o CI né da mesma forma ficou aqui mesmo estrutura mas você percebe que o CIDI agora aqui, ele criou um sub-item, ele criou aqui mais um item na hierarquia.

**[13:49]** E se eu vir aqui no sumário, ele me mostra aqui, CIDI barra deploy Kubernetes. Por quê? Porque eu estou invocando aquele meu workflow. E outra coisa muito importante é, você percebe que eu ter executado aqui o meu CIDI fake, não disparou o deploy fake. Na verdade, a execução é feita na própria instância, vamos dizer assim, do CICD fake. Eu não gero aqui uma nova execução. Então, ele não está executando ali como se fosse um outro processo vamos dizer assim então é tudo na mesma execução ali do workflow ele simplesmente pega os comandos do workflow e executa no mesmo processo vamos dizer assim então aqui eu tenho a execução do meu do meu workflow aqui agora de forma reaproveitável.

**[14:47]** Mas tem um ponto aqui que é muito importante. Dessa forma aqui, eu já comecei a reaproveitar mais a execução aqui do meu workflow. Já consigo fazer diversos deploys no meu ambiente. Mas a gente sabe que toda vez que eu mudo ali o meu ambiente eu posso ter os comportamentos de forma parecida na que simplesmente fazer um depoimento no cobernet mas os parâmetros de execução provavelmente vão ser diferentes eu vou utilizar uma imagem diferente eu vou utilizar um arquivo em uma diferente ou depois em outros ambientes também eu vou ter que sempre trabalhar com parametrização e aqui eu não tenho nada em relação a isso você já viu como criar input no seu workflow utilizando o próprio parâmetro de input e agora a gente precisa fazer a mesma coisa aqui para criar os parâmetros e gerar um reaproveitamento ainda mais eficiente e evoluir aqui esse workflow.

**[15:49]** Então, vamos fazer isso no próximo vídeo.

---

← [Introdução](../m09-reaproveitamento-de-workflows/dp07-m09-a01-introducao.md) · [Worflow_call com parâmetros de input](../m09-reaproveitamento-de-workflows/dp07-m09-a03-worflow-call-com-parametros-de-input.md) →
