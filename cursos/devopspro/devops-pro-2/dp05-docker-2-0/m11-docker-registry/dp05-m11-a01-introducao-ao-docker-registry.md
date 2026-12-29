---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Registry"
aula: 1
titulo: "Introdução ao Docker Registry"
duracao: "05:02"
status: transcrita
conteudo_id: 501
video_id: "c64963df-877b-4ed7-b8f1-99033235d480"
temas: []
---

# Introdução ao Docker Registry

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Registry](dp05-m11-docker-registry.md)

← [Quiz 04](../m10-quiz-04/dp05-m10-a01-quiz-04.md) · [Docker Hub](../m11-docker-registry/dp05-m11-a02-docker-hub.md) →

## Transcrição

**[00:00]** Antes da gente falar mais sobre imagem, entrar a fundo na otimização de imagens de container com Dockerfile, eu quero falar também sobre um assunto muito importante, que é sobre Docker Hash, sobre repositórios de imagens Docker. E você vai ver que vai fazer todo sentido também na hora da gente otimizar a nossa imagem. O que acontece? No modelo que eu estou trabalhando até agora, construindo imagens, executando aqui com container no meu ambiente, eu estou fazendo tudo isso no meu ambiente local aqui, na minha máquina, no meu desktop, você está fazendo aí no seu notebook, enfim. No nosso ambiente aqui local, eu estou construindo aqui a minha imagem, certo? E estou rodando aqui tudo localmente. imagem, certo? E estou rodando aqui tudo localmente, mas o objetivo da gente aqui não é esse. O objetivo é pegar e rodar esse cara aqui no servidor. Então, eu teria que pegar essa imagem aqui e colocar no servidor para depois pegar aqui e criar o nosso container lá no servidor dessa forma que eu tô trabalhando nesse momento que que eu tenho que fazer pegar todo o código da minha aplicação o docker file e executar aqui o docker build direto no servidor para depois executar o container e criar ali o processo sendo executado dentro do container.

**[01:25]** Essa não é uma forma muito eficiente de se trabalhar, né? Toda vez que criar ali um container, precisar passar pelo processo de construção de imagem. E aí que entra o Docker Registro. O Docker Registro é o terceiro elemento da arquitetura do Docker, onde eu utilizo como repositório de imagens. Novamente, como se fosse o Git para imagens de container. O Git é para repositório de código e o Docker Registro para imagens Docker. Certo? Então, o processo aqui vai ser bem diferente. Eu vou colocar esse cara aqui em um terce terceiro elemento no intermediário aqui que vai ser o docker-hast, colocar ele aqui opa fiz besteira trazer aqui para plano de fundo certo mudar aqui a cor também esse cara vai vir aqui para um registro da vida, certo? Assim, ó, vai para o Docker REST e a partir do Docker REST do repositório, quando eu for executar aqui o container dentro do servidor, eu vou puxar a imagem do Docker REST do repositório e criar ali o meu container, passando pelo processo de build da imagem de construção da imagem apenas uma vez aqui no meu ambiente local não fluxo vai ser mais ou menos dessa forma aqui eu vou construir a imagem aqui localmente na e vou colocar lá no resto eu mudar aqui a cor, vou colocar ali no registro e depois eu vou criar o container

**[03:08]** aqui direto pelo servidor, puxando a imagem lá do registro. E como eu disse antes, lá atrás falando sobre arquitetura do Docker, o principal serviço de Docker REST, de repositório de imagens, é o Docker Hub. ele é como se fosse o github só que para repositório de imagem docker então o primeiro passo para a gente começar a trabalhar com repositório de imagens para pegar a nossa imagem e distribuir para outras pessoas na equipe e na empresa é criar uma conta lá lá no Docker REST. Você vai perguntar agora, pô, Fabrício, mas eu só tenho o Docker REST? Não, você pode criar repositórios de imagens de containers, imagens Docker, em diversos outros serviços.

**[03:56]** O Azure tem com o Azure Container REST, a AWS tem com o Elastic Container REST, tem o do Google também, que agora eu não lembro o nome. Mas eu vou colocar as opções aí embaixo. Você tem também na DigitalOcean. Você tem como criar em um ambiente on-premise, utilizando o Harbour. Inclusive, a gente vai fazer isso mais na frente aí no curso. Montar um repositório com o harbo tem diversas formas para você trabalhar com repositório de imagens mas eu recomendo que você crie lá no docker uma conta porque cara ele é gratuito você consegue colocar quantas imagens públicas você quiser é a melhor forma de você começar a trabalhar distribuindo as suas imagens docker e, cara, você vai utilizar bastante, o tempo inteiro você vai utilizar lá o docker hub.

**[04:52]** Então, o próximo passo aqui vai ser a gente ver mais sobre o docker hub, criar a conta e eu te explicar como é que funciona lá a estrutura do docker hub. Vamos lá.

---

← [Quiz 04](../m10-quiz-04/dp05-m10-a01-quiz-04.md) · [Docker Hub](../m11-docker-registry/dp05-m11-a02-docker-hub.md) →
