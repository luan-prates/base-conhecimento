---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "CI e CD"
aula: 6
titulo: "Executando a imagem final da aplicação"
duracao: "05:30"
status: transcrita
conteudo_id: 10386
video_id: "daca29fe-e224-4aff-8bf7-512100dadd09"
temas: []
---

# Executando a imagem final da aplicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [CI e CD](f330-m31-ci-e-cd.md)

← [Criando o workflow de CI CD](../m31-ci-e-cd/f330-m31-a05-criando-o-workflow-de-ci-cd.md) · [Introdução ao keycloak](../m32-autenticacao-com-keycloak/f330-m32-a01-introducao-ao-keycloak.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula passada a gente fez com sucesso a nossa pipeline de CICD e geramos até aqui o nosso novo, o nosso primeira tag, a nossa primeira imagem lá no repositório do Docker Hub Público. Então, como que a gente pode usar esse cara agora para executar a nossa aplicação em qualquer ambiente que esteja rodando o Docker? É simples, a gente vai copiar esse cara aqui, que é a imagem, a gente vai até o nosso Docker Compose e aqui onde tem o build, para ele buildar na hora, a gente vai comentar e a gente vai usar image e vamos colocar isso aqui. Depois a gente precisa voltar lá e pegar essa última parte que é a tag da imagem, então vamos colocar aqui a tag da imagem.

**[00:47]** E é isso, a gente já tem aqui o .env, vamos ver se eu estou com o .env configurado, eu nem estou com o .env configurado aqui, deixa eu copiar e colar e colocar aqui o .env Então, ele vai rodar como development, vamos por aqui, production, esses dois caras, deixa eu ver, eu posso pegar daqui, eles são bem extensos, mas deixa eu pegar esse daqui, e aí aqui a gente mete esse cara aqui, beleza, vai estar tudo rodando com localhost, banco de dados também rodando com localhost. Ok, então vamos lá, vamos ver se vai executar com sucesso. Então, docker compose up-d. Opa, acho que dessa vez eu preciso, deixando o meu docker aqui, deixa eu ver se ele está, resources, wsl, habilitar, apply and restart.

**[01:51]** Ok, vamos ver agora, docker ps, agora sim, docker compose up-d. Então vamos subir o mysql e o Revit, docker compose logs. Então, acho que já está de pé, vamos ver, mysql, ready for connections, beleza, clear. docker compose, menos, menos, profile app, up-d. Então agora ele vai baixar a nossa aplicação, que está lá no docker hub. Beleza, então vamos lá aqui, docker ps, está executando, vamos ver aqui, docker logs, menos f, tá beleza, então a nossa aplicação executou, mas deu algum erro aqui, connection refused.

**[03:09]** Ele não conseguiu se conectar com o mysql, vamos, e ele também não está conseguindo, ah tá, pera aí, vamos fazer um teste aqui. Na verdade a gente está com esse env apontando pra cá, mas acho que tem que mudar aqui pra Revit e esse aqui pra mysql, que no caso são o nome dos containers aqui, né. Então vamos ver aqui se vai de novo, docker compose, up-d, menos, menos, force, recreate. Ah, ele vai recriar tudo, droga. Tá, vamos ver agora a nossa app.

**[04:04]** Starting, started, completed, conectou com sucesso, e beleza, ele só não conseguiu criar, ele só não conseguiu criar automaticamente as filas, ele não executou o admin corretamente aqui, depois a gente, eu vou dar uma olhada porque que ele não conseguiu executar o admin corretamente aqui, mas conseguiu se conectar corretamente, ó, creation new connection, conseguiu se conectar corretamente com o Revit e com o mysql. Então, show de bola. Pra não ter esse tipo de erro, né, principalmente em production, o que a gente pode fazer é o seguinte, ó. Vamos ver aqui, se eu só lembrar qual que é o nome da propriedade, é isso aqui, ó, copiar esse cara, vamos vir aqui em env, ah tá, ele já tá aí embaixo, autocreate false.

**[05:00]** Ok, é, então é isso, eu vou na próxima aula entender o porquê que ele não conseguiu criar corretamente, ou até mesmo porque que ele tentou criar, né, deixa eu te dar um sign, é, que probleminha é esse aqui com o Revit, mas já está funcionando, né, a gente já conseguiu baixar a imagem do Docker que foi publicado e buildado através do nosso CI, né, então, show de bola. É isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando o workflow de CI CD](../m31-ci-e-cd/f330-m31-a05-criando-o-workflow-de-ci-cd.md) · [Introdução ao keycloak](../m32-autenticacao-com-keycloak/f330-m32-a01-introducao-ao-keycloak.md) →
