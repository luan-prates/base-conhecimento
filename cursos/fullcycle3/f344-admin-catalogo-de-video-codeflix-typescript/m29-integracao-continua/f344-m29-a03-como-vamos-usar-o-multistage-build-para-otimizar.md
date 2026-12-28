---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração Contínua"
aula: 3
titulo: "Como vamos usar o multistage build para otimizar a produção da imagem"
duracao: "04:38"
status: transcrita
conteudo_id: 12221
video_id: "12d1a173-8ea6-4690-bf5a-aae91ff78547"
temas: []
---

# Como vamos usar o multistage build para otimizar a produção da imagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração Contínua](f344-m29-integracao-continua.md)

← [Ignorando arquivos com .dockerignore](../m29-integracao-continua/f344-m29-a02-ignorando-arquivos-com-dockerignore.md) · [Criando imagem para produção](../m29-integracao-continua/f344-m29-a04-criando-imagem-para-producao.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continuamos a sair aqui nosso CodeFlip, nosso time do catálogo. Antes da gente começar a montar o Dockerfile de produção, eu quero que vocês entendam o desafio de fazer esse CI, porque se fosse apenas, ah, eu vou fazer ali a imagem de produção otimizada, estava até muito simples o nosso desafio. Mas, essa imagem de produção vai envolver também a necessidade de a gente criar uma pré-versão dela focada em desenvolvimento, ou seja, que vai instalar aquelas coisas que estão ali em DevDependence, porque a gente só vai conseguir rodar testes e tudo mais se a gente instalar Jest e as outras ferramentas que estão sendo usadas ali para desenvolvimento.

**[00:53]** Então, como que a gente criaria esse Dockerfile de produção? Para poder atender essas necessidades? A resposta está no MultistageBuild, que vocês viram lá no módulo, lembra lá do módulo inicial de Docker, que inclusive acho que tem um desafio de projeto que você tem que entregar? Pois é. Então, vamos dar uma olhada como que a gente vai fazer essa questão que o MultistageBuild vai nos ajudar. Então, vamos simular que a gente tem o MultistageBuild e a gente vai trabalhar com três camadas. Vamos trabalhar com três camadas.

**[01:41]** A primeira camada nós vamos chamar de Development. A segunda camada nós vamos chamar de Builder. E a última camada vai ser a Production, que vai ser a versão final que vai rodar em produção definitivamente. Então, nós temos esse MultistageBuild aqui. Deixa eu até colocar isso aqui depois para eu saber exatamente o que eu estou falando de MultistageBuild. Então, a princípio, o legal de MultistageBuild é que eu posso compilar a imagem até um determinado step. Então, eu posso inicialmente compilar ela apenas aqui nessa etapa.

**[02:34]** Ela já está gerada, roda os testes e depois eu continuo. Então, isso aqui vai ser bem legal, porque eu vou ter a opção de compilar a imagem porque eu já vou aliar toda essa necessidade de ter uma versão para desenvolvimento, já poder rodar os testes e depois, de forma otimizada, porque isso aqui já vai estar gerado, eu vou para o Builder. E por que eu tenho esse Builder? Porque aqui nós vamos produzir a pasta de Ist e a NodeModules para a produção. E às vezes, no meio aqui da instalação, outros pacotes são baixados, um monte de outras coisas são baixadas ali que não são necessárias, aí eu apenas pego a pasta de Ist e a NodeModules e copio aqui para a produção.

**[03:28]** Então, eu descarto todo o lixo que tinha em Builder e tudo que não é necessário em development. Então, a gente alia todo esse processo aí. Então, nós vamos trabalhar com três etapas. O entendimento disso aqui é muito importante. Se a gente gerasse apenas somente a produção direto ou Builder e Production, aí eu teria que ter uma execução, dar de desenvolvimento para poder rodar os testes, aí eu teria que rodar de produção. Ele não iria otimizar ali o cache e é justamente o que a gente está fazendo aqui. Colocando dentro desse Dockerfile, a gente está aproveitando muito as camadas do Docker para poder entregar o nosso artefato mais rápido.

**[04:21]** Quanto mais rápido a gente produzir, vai ser melhor. Então, eu queria esclarecer isso aqui, porque agora vocês já têm ideia do que vai ser feito na próxima aula, quando eu começar a montar o Dockerfile, é ficar muito mais claro. Então, vamos evoluir nossa saga. É isso aí e até a próxima.

---

← [Ignorando arquivos com .dockerignore](../m29-integracao-continua/f344-m29-a02-ignorando-arquivos-com-dockerignore.md) · [Criando imagem para produção](../m29-integracao-continua/f344-m29-a04-criando-imagem-para-producao.md) →
