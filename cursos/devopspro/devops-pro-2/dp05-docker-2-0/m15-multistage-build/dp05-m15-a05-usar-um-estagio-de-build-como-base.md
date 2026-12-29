---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Multistage Build"
aula: 5
titulo: "Usar um estágio de build como base"
duracao: "04:04"
status: transcrita
conteudo_id: 522
video_id: "40975897-c9c5-41ad-8bda-e23dca906bc3"
temas: []
---

# Usar um estágio de build como base

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Multistage Build](dp05-m15-multistage-build.md)

← [Imagem externa no Multistage build](../m15-multistage-build/dp05-m15-a04-imagem-externa-no-multistage-build.md) · [Quiz 07](../m16-quiz-07/dp05-m16-a01-quiz-07.md) →

## Transcrição

**[00:00]** Um outro recurso que eu posso fazer aqui também é utilizar uma imagem intermediária como base para uma outra imagem que inclusive pode ser intermediária. Como assim, Fabrício? Eu criei aqui o build, minha imagem intermediária build. Mas digamos que nesse meio tempo, nesse caminho aqui da minha imagem app e a build, eu quero ter uma outra imagem certo? pra fazer essa copy aqui, pra fazer esse copy aqui do Fabrício Veronese package no pacote bin pra criar uma segunda imagem intermediária mas a minha imagem aqui que eu vou utilizar como base vai ser a minha primeira imagem intermediária.

**[00:47]** Então eu posso botar aqui from build e aí eu vou utilizar essa imagem como base para essa imagem intermediária aqui. E aí eu coloco aqui from build as, boto aqui package underscore build. package underscore build que aí, aqui eu vou ter tanto o executável o binário, né? executável é coisa de Windows, mas eu vou ter aqui o meu binário, né? Que eu vou poder aqui utilizar e eu vou também ter a cópia aqui do meu pacote .bin certo? E aí, olha o que eu posso fazer, eu posso vir aqui e fazer dois copies do package build. Aqui, ó. Do build main, né? Aqui pro meu diretório main.

**[01:34]** Ou melhor, do meu arquivo main, do meu binário main. E também do meu pacote bin. Posso pegar aqui, ó. Do pacote bin. Também aqui, ó. E fazer aqui a cópia. Vou até botar aqui o workdir do build novamente. Ou posso botar aqui, se eu quiser botar separado, melhor ainda. Vou botar aqui no package, aqui vai estar no package, aqui vai estar no build. E aí eu faço a cópia Tudo dessa imagem aqui Eu vou ter uma segunda imagem intermediária Utilizando a primeira De intermediária como base Para otimizar aqui ainda mais a construção Certo? E aí o que eu vou fazer? Eu viro aqui Deixa eu sair Executar aqui novamente o build ele vai mudar ali ele vai ter ali no caso mais uma imagem intermediária show de bola você vê aqui eu tenho todo o meu processo utilizando aqui o build depois aqui o pkg fazendo a cópia do pacote e se eu vir aqui e executar esse cara de novo der aqui um run é que no caso ele já está aqui rodando com o outro container mas se eu matar esse cara docker container rm menos f beleza, executar aqui novamente o container beleza vamos ver aqui ó ele tá funcionando e se eu vir aqui docker pegar aqui a imagem docker container rs pegar aqui ó docker container ls, pegar aqui, docker container exec-it, passando aqui, barra bin, barra sh,

**[03:35]** olha lá, dou um ls, está lá os dois da mesma forma. Então, eu posso criar várias imagens intermediárias, utilizar como base outras imagens intermediárias. E esse é o poder do Multistage Build. Por isso que eu quis criar um capítulo só para ele, para você entender todo o poder do Multistage Build. Então agora eu tenho certeza que você sabe as possibilidades que o Multistage Build te dá e aonde você pode aplicar.

---

← [Imagem externa no Multistage build](../m15-multistage-build/dp05-m15-a04-imagem-externa-no-multistage-build.md) · [Quiz 07](../m16-quiz-07/dp05-m16-a01-quiz-07.md) →
