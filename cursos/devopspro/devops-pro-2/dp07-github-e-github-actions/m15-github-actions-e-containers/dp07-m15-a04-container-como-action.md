---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "GitHub Actions e Containers"
aula: 4
titulo: "Container como Action"
duracao: "04:12"
status: transcrita
conteudo_id: 954
video_id: "d3f30507-ddf2-40a2-a51c-961e4c78aa9b"
temas: []
---

# Container como Action

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [GitHub Actions e Containers](dp07-m15-github-actions-e-containers.md)

← [Container para Executar Jobs - Material](../m15-github-actions-e-containers/dp07-m15-a03-container-para-executar-jobs-material.md) · [Service Containers](../m15-github-actions-e-containers/dp07-m15-a05-service-containers.md) →

## Transcrição

**[00:00]** Agora que você já sabe como executar aqui um container como agente de execução do seu job, vamos ver agora como utilizar um container agora nas nossas actions. Então, eu vou tirar esse cara aqui, que agora eu quero executar aqui com o Ubuntu Latest. E como exemplo, eu vou fazer aqui algo bem simples para você ver a diferença entre a execução com o meu runner, utilizando aqui o Ubuntu e utilizando um container, que eu também vou utilizar aqui no caso um container baseado na imagem do Alpine. Então eu vou tirar esses caras aqui, certo? Vou tirar esse checkout aqui também e eu vou fazer o seguinte primeiro eu vou botar aqui como nem me é execução do Rani no Rani certo e eu vou executar aqui o comando cat barra etc Opa barra os-release que a gente vai pegar aqui o meu sistema operacional as informações aqui do meu sistema operacional e da minha distribuição Linux que no caso aqui vai aparecer o Ubuntu já que eu estou utilizando aqui o Ubuntu certo?

**[01:22]** e agora eu vou fazer o seguinte eu vou fazer o seguinte. Eu vou utilizar aqui a execução no container. Beleza? Pra executar num container, eu vou utilizar uma sintaxe parecida da que eu estou, quando eu estou utilizando ali uma action. Eu vou utilizar aqui o uses também. Só que ao invés de eu declarar aqui uma action eu vou utilizar aqui o uses também só que ao invés de declarar aqui uma action eu vou declarar que eu vou utilizar uma imagem doc e aí eu vou declarar qual imagem que eu vou utilizar no caso aqui alpine latest dessa forma aqui e assim como em actions eu vou passar aqui os meus parâmetros utilizando o if mas no container eu não tenho os parâmetros é de uma action não tem ali os elementos chave valor eu vou ter aqui o entry point que é o comando de inicialização do container que a gente utiliza para inicializar um container e aí no caso eu vou botar aqui o cat e eu vou passar aqui também o args que são os argumentos então vou sempre trabalhar com o entry point e o args é claro que ele vai sobre escrever o que tiver ali no meu container então eu coloco aqui o cat né aqui o comando do entry point e aqui o args eu vou colocar na o arquivo etc os release se eu comitar esse cara botar aqui containers, faço aqui o commit unpush e agora eu volto aqui

**[03:07]** em actions e vou executar aqui o teste containers e aí ele vai mostrar pra mim, quando eu estiver executando no meu agente, ele vai me mostrar aqui que ele está rodando no Ubuntu e no outro ele vai me mostrar que está rodando no Alpine inclusive ele já executou ele fez aqui o pool da imagem se a gente olhar aqui a execução do runner beleza aqui estou utilizando o Ubuntu 22.04.4 nome Ubuntu versão todas as informações aqui do sistema operacional e se eu vir aqui no container, mesma coisa mais com o Alpine. Então você percebe que fazendo dessa forma aqui, eu vou executar o container numa action específica.

**[03:57]** Então se você quiser executar uma única ação dentro de um container, você consegue fazendo dessa forma beleza agora eu vou mostrar para você como utilizar o container como um serviço dentro do GitHub Actions.

---

← [Container para Executar Jobs - Material](../m15-github-actions-e-containers/dp07-m15-a03-container-para-executar-jobs-material.md) · [Service Containers](../m15-github-actions-e-containers/dp07-m15-a05-service-containers.md) →
