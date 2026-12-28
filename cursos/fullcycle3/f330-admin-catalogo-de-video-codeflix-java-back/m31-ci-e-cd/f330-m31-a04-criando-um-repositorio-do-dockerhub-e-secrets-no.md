---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "CI e CD"
aula: 4
titulo: "Criando um repositório do dockerhub e secrets no github actions"
duracao: "04:09"
status: transcrita
conteudo_id: 10384
video_id: "94d896ca-7f2d-4f15-a73b-4526821e5023"
temas: []
---

# Criando um repositório do dockerhub e secrets no github actions

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [CI e CD](f330-m31-ci-e-cd.md)

← [Criando o workflow de CI](../m31-ci-e-cd/f330-m31-a03-criando-o-workflow-de-ci.md) · [Criando o workflow de CI CD](../m31-ci-e-cd/f330-m31-a05-criando-o-workflow-de-ci-cd.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E nessa aula, a gente vai configurar o básico e rápido do que a gente precisa no Docker Hub, pra gente poder puxar, ou seja, enviar a nossa imagem do Docker pronta pra ser executada. Então, entra aqui, hub.docker.com, você vai entrar no site, vai criar sua continha, e aí quando estiver tudo pronto, você volta aqui neste momento, então pode pausar e ir lá. Ok, então, tendo a sua continha, não precisa ser premium, tá? Free mesmo, a gente vai fazer o seguinte, a gente vai vir aqui em Create Repository, e a gente vai colocar o nome dele. Então, eu vou colocar o nome que a gente já está acostumado aqui, ó. Esse cara aqui. FC3, Admin, Catálogos, Admin, Catálogo de Vídeos, Java. Public Repository for SAUS. Beleza. Então, vamos criar aqui.

**[01:14]** Ok, já criou o nosso repositório. Então, é isso aqui que a gente precisa ter. O próximo passo é a gente vir até a parte de Account Settings e Security. Então, clica em Account Settings e vem até aqui em Security. Aqui vocês vão gerar um novo Access Token. Então, clique em New Access Token e a gente vai usar GitHub Actions Token. Read, Write, Delete. Delete não precisa, né? Então, Read and Write Only. Generate. Ok. Então, ele vai gerar aqui o tokenzinho, você vai copiar esse token, tá? Então, a gente vai usar esse token e o nome de usuário aqui depois.

**[02:06]** Então, você pode salvar esse cara em algum lugar, tá? Não perca porque vai ser importante. Aonde vai ser importante? Aqui, ó. Vamos lá. Já vou configurar pra vocês, ó. Entre aqui no repositório de vocês, né? A gente vai usar esse token aqui no GitHub Actions, mas pra configurar esse token a gente tem que vir aqui em Settings. A gente precisa vir aqui dentro de Security, Secrets, Actions. Tá vendo? Dentro de Secrets e Variables tem Actions. Aqui também tem algumas coisas, mas a gente usa como Secret mesmo e tá valendo. Então, Environment Secrets. Vamos adicionar um New Repository Secret.

**[02:59]** O nome do Secret. Então, a gente vai colocar aqui, ó. É Docker Hub User e a gente vai colocar o seu Username. Então, Deploy de Sexta. Deixa eu abrir lá de novo aqui pra não ter falha. Então, Deploy de Sexta de Secret. E agora vamos copiar isso aqui. Docker Hub PwD. Então, você vai colocar isso aí. E é isso. Estamos prontos pra próxima aula que é pra configurar de fato o Workflow de CIFD que é pra além de fazer os testes, buildar a imagem inteira e puxar aqui pro Docker Hub pra que a gente possa fazer o download e usar na execução. Para os mais espertinhos, eu com certeza vou revogar esse meu access token aqui.

**[03:56]** Então, já parei agora porque ele foi liqueado. Então, é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Criando o workflow de CI](../m31-ci-e-cd/f330-m31-a03-criando-o-workflow-de-ci.md) · [Criando o workflow de CI CD](../m31-ci-e-cd/f330-m31-a05-criando-o-workflow-de-ci-cd.md) →
