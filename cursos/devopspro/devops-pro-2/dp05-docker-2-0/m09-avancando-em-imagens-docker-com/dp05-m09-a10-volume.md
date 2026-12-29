---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 10
titulo: "VOLUME"
duracao: "01:37"
status: transcrita
conteudo_id: 493
video_id: "2106020f-168e-4b26-a726-d1476047133a"
temas: []
---

# VOLUME

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [ENV](../m09-avancando-em-imagens-docker-com/dp05-m09-a09-env.md) · [ARG](../m09-avancando-em-imagens-docker-com/dp05-m09-a11-arg.md) →

## Transcrição

**[00:00]** O volume é quando eu quero trabalhar com um diretório dentro do meu container que vai trabalhar como um volume, não vai ser simplesmente um diretório. Então, exemplo aqui, o barra app. Se eu estou trabalhando com o barra app como um diretório onde eu vou colocar os meus arquivos e vou utilizar como um diretório de trabalho, eu vou utilizar o workd. Mas, caso eu queira que esse barra app seja um volume que eu vou utilizar o workdir mas caso eu queira que esse barra app seja um volume que eu vou utilizar no meu container e a gente vai falar sobre o volume depois mais para frente aqui no curso eu vou utilizar o volume ou volume e aí ele vai fazer isso para mim se eu vir aqui, ó exit, saio aqui e quando eu executo aqui o docker build ele vai reconstruir aqui pra mim, se eu executar aqui novamente, ele vai executar, beleza, eu vou ter aqui o barra app, mas esse cara vai ser um volume, ele não vai ser necessariamente o diretório de trabalho, ele vai tá mapeado fora do container também na seu ver aqui ó doc inspect o Ubuntu então executa aqui ó ele vai estar aqui ó como um volume certo por enquanto entenda isso quando eu especifico aqui o volume, eu estou criando um volume para o meu container.

**[01:29]** Eu estou especificando que eu vou utilizar um volume aqui no meu container. Quando a gente voltar para falar sobre volume, eu vou aprofundar nesse cara.

---

← [ENV](../m09-avancando-em-imagens-docker-com/dp05-m09-a09-env.md) · [ARG](../m09-avancando-em-imagens-docker-com/dp05-m09-a11-arg.md) →
