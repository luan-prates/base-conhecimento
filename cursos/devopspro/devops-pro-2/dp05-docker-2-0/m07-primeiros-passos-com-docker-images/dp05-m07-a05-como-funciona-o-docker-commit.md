---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Primeiros passos com Docker Images"
aula: 5
titulo: "Como funciona o Docker Commit"
duracao: "01:42"
status: transcrita
conteudo_id: 478
video_id: "68a542af-6943-4936-ae16-fbfb38a536d9"
temas: []
---

# Como funciona o Docker Commit

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Primeiros passos com Docker Images](dp05-m07-primeiros-passos-com-docker-images.md)

← [Formas de criar uma Imagem Docker](../m07-primeiros-passos-com-docker-images/dp05-m07-a04-formas-de-criar-uma-imagem-docker.md) · [Docker Commit na Prática](../m07-primeiros-passos-com-docker-images/dp05-m07-a06-docker-commit-na-pratica.md) →

## Transcrição

**[00:00]** Mas antes da gente ir para a parte prática e criar a imagem com o Docker Commit, deixa eu te explicar o que é o Docker Commit. O Docker Commit é a forma mais simples de criar uma imagem de container. E ela é criada baseada em um container. Eu vou pegar todo o file system do meu container e vou criar ali uma imagem. Como é que funciona esse cara? Lembra que eu falei, deixa show abrir aqui e mostrar a tela mas já que eu falei que toda vez que eu utilizo uma imagem que eu crio uma imagem eu estou criando aqui uma camada de filesystem de somente leitura né esse cara que ele é somente leitura, esse carinha aqui, ele vai ser somente leitura, porque ele é uma imagem, e o container, ele é uma camada de leitura e escrita, uma fina camada de file system que eu coloco aqui acima da minha imagem, e esse cara é de leitura e escrita o que o docker commit faz ele pega a camada que da imagem camadas de filesystem da imagem a camada de somente leitura aqui do container pega esse cara aqui na transforma ele em somente leitura e esse carinha vai virar aqui uma imagem.

**[01:26]** Basicamente é isso que o Docker commit faz, ele pega ali um container e cria uma imagem fazendo com que todo o file system da imagem que foi utilizada para criar o container mais essa camada de leitura escrita vire a imagem.

---

← [Formas de criar uma Imagem Docker](../m07-primeiros-passos-com-docker-images/dp05-m07-a04-formas-de-criar-uma-imagem-docker.md) · [Docker Commit na Prática](../m07-primeiros-passos-com-docker-images/dp05-m07-a06-docker-commit-na-pratica.md) →
