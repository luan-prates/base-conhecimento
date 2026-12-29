---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Primeiros passos com Docker Images"
aula: 9
titulo: "Como usar a imagem Docker no modo raiz"
duracao: "01:47"
status: transcrita
conteudo_id: 482
video_id: "e945e955-0504-40b5-8348-497a0670cf11"
temas: []
---

# Como usar a imagem Docker no modo raiz

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Primeiros passos com Docker Images](dp05-m07-primeiros-passos-com-docker-images.md)

← [Entrando mais a fundo na imagem](../m07-primeiros-passos-com-docker-images/dp05-m07-a08-entrando-mais-a-fundo-na-imagem.md) · [Quiz 03](../m08-quiz-03/dp05-m08-a01-quiz-03.md) →

## Transcrição

**[00:00]** Show de bola, então você entendeu mais sobre a construção de imagem, a gente entrou ali dentro da construção da imagem, inspecionou as informações da imagem, conseguimos descompactar a imagem, executar ela fora do Docker, utilizando só o File System criado por ela, utilizando o Overlay. Entendemos também o padrão de construção de imagem determinado pela OCI, toda a estrutura com JSON, as layers, foi muito maneiro. Mas utilizar o Docker commit para criar imagens não é uma maneira eficiente, porque você viu que eu tenho que criar um container utilizando uma imagem como base, fazer todo o processo de construção na mão. Então, criar o container para fazer esse processo não é algo simples, não é algo que eu consiga automatizar com facilidade, não é algo que eu consiga distribuir com facilidade, muito menos versionar.

**[01:00]** Então, utilizar o Docker Commit é legal para dar os primeiros passos, mas não é a maneira que você vai fazer ali no seu dia a dia. E, inclusive, se você ver alguém trabalhando com o Docker commit, orienta, fala ali, putz, olha, cara, Fabrício, fiz o curso ali de Docker do Fabrício e, cara, ele falou aqui que não é a melhor forma por conta disso. Eu vi com ele o processo de construção, como é que é complexo. Vamos trabalhar da melhor forma forma que é utilizando o dockerfile então nos próximos vídeos eu vou explicar para você mais a gente vai entrar mais a fundo no mundo de containers de criação de imagens de containers com docker só que agora da maneira profissional entendendo os elementos do dockerfile então vamos

---

← [Entrando mais a fundo na imagem](../m07-primeiros-passos-com-docker-images/dp05-m07-a08-entrando-mais-a-fundo-na-imagem.md) · [Quiz 03](../m08-quiz-03/dp05-m08-a01-quiz-03.md) →
