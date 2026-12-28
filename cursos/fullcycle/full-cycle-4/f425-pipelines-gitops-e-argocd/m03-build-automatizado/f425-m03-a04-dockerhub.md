---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Build Automatizado"
aula: 4
titulo: "Dockerhub"
duracao: "04:40"
status: transcrita
conteudo_id: 18946
video_id: "d939878a-411a-44cc-ac4f-1712b646eeb7"
temas: []
---

# Dockerhub

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Build Automatizado](f425-m03-build-automatizado.md)

← [Registry](../m03-build-automatizado/f425-m03-a03-registry.md) · [Demo CI Docker](../m03-build-automatizado/f425-m03-a05-demo-ci-docker.md) →

## Transcrição

**[00:00]** Bom, como a gente já falou, a gente vai utilizar o Docker Hub. E por que a gente vai utilizar o Docker Hub? A gente podia também utilizar o GHCR, que é o repositório de imagens, é o registro do Git, né? Que já tem lá uma integração com a nossa pipeline. Mas, aqui no nosso treinamento, a gente preferiu usar o Docker Hub porque a gente quer utilizar o Docker Hub porque a gente quer ter um pouco mais de fluidez com alguns conceitos que a gente está focando aqui. E a gente vai utilizar o Docker Hub também, porque ele é a porta de entrada para o próximo tópico do nosso treinamento, que é o Docker Build Cloud. Bom, ele já tem uma integração nativa, então aqui a gente vai garantir uma maior fluidez entre os conceitos e a utilização dos nossos recursos. Ou seja, ele vai fazer o build lá dentro do Docker Build Cloud e aí entrega o...

**[00:56]** onde vai ficar armazenada a nossa imagem vai ser no nosso Docker Hub então a gente começa a ter também uma melhor eficiência dos nossos recursos porque as imagens base que a gente está criando, a nossa imagem ela já vive no nosso Hub, por exemplo, as imagens do Eclipse que a gente está utilizando e como elas já estão no mesmo ambiente, a gente começa a ter uma integração única e uma autenticação única, ou seja, a mesma autenticação que a gente faz o pull das imagens, a gente faz o push e a gente faz o build. Então a gente começa a ter uma eficiência melhor entre as etapas do nosso processo. E outro ponto importante também, além da integração mais fluida e da eficiência entre as etapas, a gente tem um ponto importante que é a governança.

**[01:45]** Ou seja, a gente tem o melhor controle da versão e das etiquetas das imagens. Bom, cada versão da nossa imagem tem um ID único e imutável. Ou seja, a versão que a gente sobe lá, a gente garante que ela não vai mudar o ID dela. Ou seja, se a gente atualiza a versão da nossa imagem, ela vai gerar um novo ID único. Então, gerando um novo ID único, a gente nunca vai ter a possibilidade de estar utilizando uma versão quebrada. Ou se a gente coloca lá uma versão que está ruim, com algum defeito ou com algum bug, a gente consegue voltar à versão através do ID único dele. A gente também consegue ter um controle do tamanho das imagens que a gente está criando.

**[02:35]** Ou seja, quando a gente criou uma versão que ficou um pouco maior, a gente consegue rastrear lá através dos IDs imutáveis e dos códigos de versão. E o outro ponto, também interessante, que a gente tem segurança na utilização das imagens. Ou seja, como a gente está no repositório oficial do Docker, a gente garante que todas as imagens que estão lá, que estão publicadas, tenham um padrão mínimo de segurança para estar lá. Como a gente está no Docker Hub oficial, a gente diminui a probabilidade de pegar As imagens com vulnerabilidades ou imagens que possam... Ter conteúdos maliciosos que podem afetar o nosso código, Porque já que está dentro do repositório do Docker Hub, Ele tem um padrão elevado lá de segurança para colocar as imagens. Bom, E outro ponto interessante também da parte de segurança é que, como A gente está utilizando o repositório oficial do Docker Hub, As imagens que estão lá, a gente tem uma confiança maior para utilizar, Né? Ou seja, a gente diminui a probabilidade e a chance de...

**[03:41]** Utilizar imagens maliciosas ou com vulnerabilidades dentro do nosso código. E quando existem algumas imagens que têm vulnerabilidades, Elas estão lá discriminadas com uma tagzinha que Tem uma vulnerabilidade que foi encontrada. Bom, esses são os principais benefícios que a gente tem aqui no Docker Hub. A gente pode colocar aqui várias coisas que a gente poderia ter de benefício, Mas aqui a gente decidiu elencar esses que são Os principais para o nosso contexto aqui do treinamento. Bom, Agora que a gente já sabe o que é o Docker Hub, o que é o registro, Como que as nossas imagens ficam armazenadas depois do processo de build, Vamos avançar. Bom, Agora a gente já sabe o que é o Docker Hub, o que é o registro de imagens.

**[04:29]** Agora a gente vai para a parte prática, Onde a gente vai colocar todos esses conceitos que a Gente aprendeu e olhar lá executando na nossa pipeline.

---

← [Registry](../m03-build-automatizado/f425-m03-a03-registry.md) · [Demo CI Docker](../m03-build-automatizado/f425-m03-a05-demo-ci-docker.md) →
