---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Criando suas próprias Actions"
aula: 1
titulo: "Introdução"
duracao: "02:58"
status: transcrita
conteudo_id: 960
video_id: "48c79b54-c4ca-4d57-81ef-62f8c800607b"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Criando suas próprias Actions](dp07-m17-criando-suas-proprias-actions.md)

← [Executando Self Hosted na Sua Máquina](../m16-self-hosted-runners/dp07-m16-a03-executando-self-hosted-na-sua-maquina.md) · [Introdução](../m17-criando-suas-proprias-actions/dp07-m17-a02-introducao.md) →

## Transcrição

**[00:00]** Fala aí pessoal, beleza? Seja bem-vindo, seja bem-vinda a mais um capítulo aqui do nosso curso de GitHub e GitHub Actions. Nesse capítulo aqui a gente vai falar sobre a criação de Actions. Sim, você vai aprender como criar sua própria Action para encapsular alguma ação que você quer executar em uma ou mais pipelines. A ideia de criar uma action customizada é, na verdade, rodar em várias pipelines, em vários workflows e até disponibilizar essa action para outras pessoas, seja galera da sua equipe, seja publicamente como um projeto open source e por aí vai. Então, esse capítulo é aqui pra você aprender como fazer isso porque eu tenho três formas diferentes de criar a minha própria action.

**[00:54]** Você pode criar utilizando composição de ações, que é o composite actions, onde você vai criar a sua action baseada em um conjunto de outras actions. Você pode criar também a sua action utilizando o código, utilizando o JavaScript para criar a sua programação, criar a sua rotina e transformar ela em uma action. E além disso, você pode também utilizar docker você pode utilizar containers para criar a sua action e a gente vai ver como fazer isso aqui nesses três cenários mas antes da gente aprender como fazer isso na prática é importante você saber em quais cenários e quais setups você pode utilizar essas actions então eu peguei aqui a documentação do GitHub, que vai estar aí embaixo na plataforma para você verificar também. E aqui eu tenho os tipos de ações que eu posso criar, o Docker Containers, JavaScript ou Composite Actions actions e ele mostra aqui para mim em quais runs quais os ambientes que ele pode executar então você vê aqui ó docker container a minha action utilizando docker container eu só posso executar em ambiente Linux então isso é importante você saber você vai ter que utilizar lá runs on o Ubuntu sendo latest não importa a versão mas você vai utilizar aqui o Ubuntu ou customizado por você um que tenha ambiente Linux e tenha o Docker instalado e aí quando a gente

**[02:36]** fala em JavaScript aí você pode utilizar aqui eh em qualquer ambiente em MacOS ou Windows. Só é importante você ver que em Docker containers você vai ter que rodar em ambiente em Linux. Então vamos lá agora aprender como trabalhar criando as nossas actions.

---

← [Executando Self Hosted na Sua Máquina](../m16-self-hosted-runners/dp07-m16-a03-executando-self-hosted-na-sua-maquina.md) · [Introdução](../m17-criando-suas-proprias-actions/dp07-m17-a02-introducao.md) →
