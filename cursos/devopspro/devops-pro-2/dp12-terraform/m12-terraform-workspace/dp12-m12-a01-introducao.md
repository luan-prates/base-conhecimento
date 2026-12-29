---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Terraform Workspace"
aula: 1
titulo: "Introdução"
duracao: "04:25"
status: transcrita
conteudo_id: 296
video_id: "cdb3976b-7820-4df0-8d3d-1b5a85b01fe9"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Terraform Workspace](dp12-m12-terraform-workspace.md)

← [Custom Condition Checks](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a06-custom-condition-checks.md) · [Workspace show](../m12-terraform-workspace/dp12-m12-a02-workspace-show.md) →

## Conteúdo

ARQUIVOS DA AULA
[https://drive.google.com/drive/folders/1ZnnxLMgh3KB9qc3j-Rg9e02dbF-HjfZf?usp=drive_link](https://drive.google.com/drive/folders/1ZnnxLMgh3KB9qc3j-Rg9e02dbF-HjfZf?usp=drive_link)

## Transcrição

**[00:00]** Então agora vamos entender um pouquinho o seguinte. A gente criou aqui o projeto Terraform de várias formas. Trabalhando com ciclo de vida, trabalhando com variáveis, com output, mudando o estado do projeto. Trabalhando com o projeto, utilizando estado remoto também para trabalhar de forma colaborativa. Mas tem um detalhe aqui muito importante. Quando eu estou trabalhando com um projeto, eu posso estar aí trabalhando com diversos ambientes. Eu tenho aqui o meu tf file, e a partir desse tf file, do meu projeto Terraform, eu quero derivar esse cara em vários outros ambientes faz sentido né porque que eu vou criar vários projetos para definir ambientes diferentes que vão ser ali na verdade para mesma aplicação para mesma solução então eu quero pegar esse meu projeto de test files e criar vários ambientes como desenvolvimento desenvolvimento certo é homologação e também produção também produção.

**[01:26]** E aí, como eu falei, vou criar vários arquivos, vou criar vários projetos Terraform, não faz sentido, porque a estrutura, os recursos que eu vou criar, os elementos de rede, enfim, a infraestrutura que eu vou criar, ela vai ser praticamente igual, até porque eu vou seguir as práticas do Tsoal Factor Apps, os fatores onde o meu ambiente de desenvolvimento, homologação, tem que ser o mais semelhante possível de produção. O que eu vou mudar, provavelmente, é o nome. Talvez o ambiente de desenvolvimento ou de homologação, vou botar menos recurso computacional, eu vou, talvez, desabilitar um auto-scan, mas tudo isso você vai parametrizar utilizando o Variables. Pelo menos você já deveria sacar isso.

**[02:13]** Se não saca, revisa o conteúdo. Mas como a gente tem o ambiente muito semelhante estruturalmente, só as variáveis é que vão mudar, os parâmetros, não faz sentido criar vários projetos terraformes e aí que entra o recurso irado no terraformes que é o Workspace. Com o Workspace você vai criar vários diretórios de trabalho você vai criar múltiplos ambientes onde você consegue a partir de um único projeto terraformes criar ali vários ambientes, onde você consegue, a partir de um único projeto Terraform, criar vários ambientes diferentes, onde você vai mudar só realmente a parametrização. Então, é importante só o seguinte, existem alguns backends que você pode utilizar para trabalhar remotamente com vários Workspace.

**[03:05]** usar para trabalhar remotamente com vários Workspace. Eu tenho aqui a lista que é o Azure ARM, o Consul, o COS, o GSC, o Kubernetes, o Local, o OSS, Postgre, Remote e o S3. Eu vou colocar a lista aí embaixo na plataforma para ficar mais claro para você e você tem que ter isso em mente, que se você estiver trabalhando com um Remote diferente, com um backend diferente desses que eu falei, você não vai conseguir trabalhar com um workspace. E um ponto muito importante também é o seguinte, eu sempre vou ter um workspace default, que vai ser o workspace padrão. padrão certo tirando isso você vai poder criar workspace deletar workspace criar novos workspace selecionar sem problema nenhum só que você vai ter sempre o default que é o padrão para você trabalhar também certo então vamos ver na prática aqui como é que a gente vai criar um workspace certo eu vou colocar o código aí embaixo também na plataforma deixa eu botar aqui na tela deixa eu compartilhar aqui eu já tenho aqui um código que aqui no caso são os meus arquivos que eu vou trabalhar certo o código vai estar embaixo também e vamos ver como trabalhar com o workspace utilizando os comandos

---

← [Custom Condition Checks](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a06-custom-condition-checks.md) · [Workspace show](../m12-terraform-workspace/dp12-m12-a02-workspace-show.md) →
