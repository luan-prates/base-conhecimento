---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Dockerfile para desenvolvimento"
aula: 7
titulo: "Estratégias para melhorar performance em sincronização de arquivos"
duracao: ""
status: material
conteudo_id: 14733
video_id: ""
temas: []
---

# Estratégias para melhorar performance em sincronização de arquivos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Dockerfile para desenvolvimento](f403-m03-dockerfile-para-desenvolvimento.md)

← [Dupla COPY e RUN](../m03-dockerfile-para-desenvolvimento/f403-m03-a06-dupla-copy-e-run.md) · [Expose](../m03-dockerfile-para-desenvolvimento/f403-m03-a08-expose.md) →

## Conteúdo

##### Estratégias para melhorar performance em sincronização de arquivos

Salve devs, blza?

Sobre a questão que comentei na aula anterior sobre cache no build de imagens, existe uma estratégia que pode ajudar a tornar o manuseio daquelas pastas de libs como node_modules mais simples em ambientes em que a sincronização destas pastas seja lento.

Esta estratégia é indicada só para situações em que você tem o comando de instalação das libs, como o `npm install` no início do container demorando muito para gerar a node_modules, por exemplo.

Veja o vídeo que eu mostro esta estratégia: [https://youtu.be/fC7ZDGHpTUQ?si=ymlIbbioNLrf2l08](https://youtu.be/fC7ZDGHpTUQ?si=ymlIbbioNLrf2l08)

É isto aí e até a próxima!

---

← [Dupla COPY e RUN](../m03-dockerfile-para-desenvolvimento/f403-m03-a06-dupla-copy-e-run.md) · [Expose](../m03-dockerfile-para-desenvolvimento/f403-m03-a08-expose.md) →
