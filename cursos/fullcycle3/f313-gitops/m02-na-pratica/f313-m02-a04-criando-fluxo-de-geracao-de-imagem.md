---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 4
titulo: "Criando fluxo de geração de imagem"
duracao: "06:39"
status: transcrita
conteudo_id: 9194
video_id: "301a2f3d-6004-4406-9f7c-bd05d1e35b51"
temas: []
---

# Criando fluxo de geração de imagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [Criando imagem Docker](../m02-na-pratica/f313-m02-a03-criando-imagem-docker.md) · [Criando e configurando repositório](../m02-na-pratica/f313-m02-a05-criando-e-configurando-repositorio.md) →

## Transcrição

**[00:00]** Bom galera, seguinte, nós nesse momento nós vamos criar o nosso pipeline de CI, a nossa ideia aqui vai ser o seguinte, nós vamos baixar o projeto e fazer o build da imagem e subir a imagem para o Docker Hub, legal? Então esse é o nosso primeiro desafio que nós vamos fazer aqui utilizando o GitHub Actions, lembrando que nós poderíamos estar utilizando qualquer outro tipo de serviço aí de pipelines, tá bom? Então o que acontece aqui? Eu vou criar um arquivo chamado de .github, um arquivo não, uma pasta, dentro dessa pasta eu vou criar uma outra pasta chamada workflows e dentro do workflows eu vou criar um arquivo chamado de, por exemplo, cd.yaml, legal?

**[01:08]** E aqui dentro começa a nossa brincadeira agora aqui. Para facilitar a nossa vida eu vou fazer o seguinte, eu vou dar um nome para esse workflow chamado de cd.githubs, vou colocar on e agora aqui a coisa começa a ficar legal, porque eu vou fazer o seguinte, toda vez que eu der um push nos branches aqui, vou colocar só main né, vou colocar assim mesmo, no branch main, aqui para mim, será que ele está reclamando porque tem espaço cd.githubs aqui, acho que não, o que eu quero que aconteça? Eu quero que aconteça alguns jobs para mim, algumas tarefas sejam iniciadas.

**[01:57]** Primeira tarefa aqui que vai acontecer, vai ser uma tarefa que eu vou chamar ela de build, então vou colocar o nome dela chamada de build, aqui para a gente mesmo, legal? Outra tarefa, build, ela vai rodar para a gente, runs on um ubuntu latest aqui para a gente. Então o que vai acontecer? O GitHub Actions ele vai se preparar para a gente uma máquina ubuntu para fazer esse cara aqui. Quais são os passos que nós vamos fazer nesse momento? Então a gente chama o steps, qual é o primeiro step que a gente quer fazer aqui? Eu quero fazer o checkout do código, ou seja, eu quero pegar o código que está no repositório git nosso, que a gente vai subir, e baixar para essa máquina do GitHub, legal?

**[02:50]** Então para isso eu vou chamar de checkout code aqui para a gente. E agora existe uma action pronta para isso no GitHub chamada de actions barra checkout arroba v2, eu acho que já está no v3, mas beleza. E agora com isso ele vai baixar o código, e agora que ele vai baixar o código a gente vai fazer o que? Nós vamos fazer o build da nossa imagem. Esse aí é o ponto mais bacana, a gente vai fazer o build da imagem e subir a nossa imagem para o docker hub. Como que nós vamos fazer isso? Então vamos lá, segunda tarefa nossa aqui, build and push image to docker hub, legal?

**[03:43]** E isso aqui a gente também tem uma action que é chamada de docker barra build traço push action arroba v1.1.0, legal? E para nós fazermos isso, nós precisamos passar informações secretas. Primeira informação é o nosso username que nós vamos utilizar. Obviamente que eu não vou pôr, sei lá, o meu username do GitHub Actions, que é Wesley Williams, que nunca deixa esse nome visível. Então o que a gente faz? Nós podemos colocar um nome que vai ser secreto, então eu vou utilizar secrets docker username aqui para mim.

**[04:35]** E o mais legal de tudo é que com isso eu cadastro isso aqui no secrets do GitHub para mim. E agora a mesma coisa eu vou fazer com o password, legal? Eu vou pegar o que é username, eu vou mudar para password aqui para mim, e aqui essa parte é password. E perfeito, legal? Outra coisa que eu vou ter que fazer é falar qual é o repositório, ou seja, que eu vou subir isso no docker hub. Então eu vou colocar repository, dois pontos, e aí eu vou ter que passar o meu username, que acaba sendo o meu namespace lá, barra gitopsfc, legal?

**[05:29]** E aqui por último nós vamos colocar as nossas tags. Quais são as tags que nós vamos utilizar para ele colocar? Uma tag a gente sabe que é o latest, legal? Mas outra tag que normalmente a gente vai colocar para, nesse caso, medir a versão do negócio, vai ser o SHA, ou seja, aquele hash que é gerado do nosso commit. Então o que eu vou fazer? Eu vou colocar assim, oh, github.sha, vírgula, esse cara aqui. Então nessa forma ele vai taguear essa minha imagem que ele gerar, tanto com o latest quanto com esse cara aqui, legal? E daí ele vai fazer o push para a gente. Nosso próximo passo vai ser o que agora?

**[06:16]** Nós vamos criar o repositório, fazer o nosso push e verificar se ele gera o build da nossa imagem. E também, obviamente, nós precisamos pegar o docker username e o password também para conseguir botar essa parada para funcionar, beleza? Então, vamos nessa!

---

← [Criando imagem Docker](../m02-na-pratica/f313-m02-a03-criando-imagem-docker.md) · [Criando e configurando repositório](../m02-na-pratica/f313-m02-a05-criando-e-configurando-repositorio.md) →
