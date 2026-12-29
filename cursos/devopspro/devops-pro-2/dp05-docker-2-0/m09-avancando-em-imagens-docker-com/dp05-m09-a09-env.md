---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 9
titulo: "ENV"
duracao: "02:15"
status: transcrita
conteudo_id: 492
video_id: "3cd74bdb-12be-435f-a11f-63b691049ed7"
temas: []
---

# ENV

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [LABEL](../m09-avancando-em-imagens-docker-com/dp05-m09-a08-label.md) · [VOLUME](../m09-avancando-em-imagens-docker-com/dp05-m09-a10-volume.md) →

## Transcrição

**[00:00]** Já a instrução env é diferente da label. A label não afeta em nada a imagem nem o container, é só metadado. O env não. Ele cria a variável de ambiente dentro do container. Eu coloco na imagem e quando eu executar o container, ele vai ter essa variável de ambiente. Então, por exemplo, se eu pegar aqui, deixa eu tirar aqui esse cara, deixa eu tirar esse cara daqui. E eu vou colocar aqui um env e especificar também trabalha com chave valor e eu vou colocar aqui ó valor opa valor underscore docker env certo vou colocar essa variável de ambiente e vou especificar aqui o valor XPTO, um valor aqui qualquer.

**[00:48]** Então, quando eu coloco aqui dessa forma, eu estou especificando uma variável de ambiente que vai estar lá no meu container. Então, se eu pegar aqui, dar um clear, botar aqui para fazer a construção, vou executar aqui o meu container beleza se eu vir aqui agora e botar um envi para visualizar as variáveis de ambiente aí ó eu tenho aqui ó o valor do meu docker envi que é o valor XPTO então aqui com o envi eu tô especificando uma variável de ambiente e colocando um valor default mas eu posso sobre escrever esse valor default eu posso vir aqui dá um clear deixa eu sair aqui e executar novamente o docker build ou melhor o docker run docker container run aqui, passar um env, certo? Como eu fiz antes, lá na aula de containers, e passar aqui, ó.

**[01:50]** Deixa eu pegar aqui, pá, beleza. Botar aqui, ó, dessa forma, botar aqui, ó, outro valor. Dessa forma aqui, executo. Se eu executar aqui o env, lá outro valor então aqui eu especifico a variável de ambiente mas eu posso subscrever a qualquer momento na hora que eu executo aqui o

---

← [LABEL](../m09-avancando-em-imagens-docker-com/dp05-m09-a08-label.md) · [VOLUME](../m09-avancando-em-imagens-docker-com/dp05-m09-a10-volume.md) →
