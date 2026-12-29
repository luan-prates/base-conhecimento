---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras Formas de Deploy"
aula: 9
titulo: "StatefullSet - Introdução"
duracao: "03:48"
status: transcrita
conteudo_id: 818
video_id: "586a24cd-7275-4b8b-8673-d545f33021fd"
temas: []
---

# StatefullSet - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras Formas de Deploy](dp06-m14-outras-formas-de-deploy.md)

← [CronJob - Prática](../m14-outras-formas-de-deploy/dp06-m14-a08-cronjob-pratica.md) · [StatefulSet - Prática](../m14-outras-formas-de-deploy/dp06-m14-a10-statefulset-pratica.md) →

## Transcrição

**[00:00]** Bom, agora a gente vai falar sobre o Stateful Set. Vamos lá, revisando aqui o deployment. A gente já falou que o deployment faz a escala das aplicações de uma forma randômica, criando a quantidade de réplicas de forma aleatória e uma forma meio louca de criar, porque faz tudo ao mesmo tempo e tal. Funciona muito bem, principalmente quando a gente trabalha com aplicações state-less aplicações que não persistem o estado que não precisa armazenar nenhuma informação ah mas Fabrício dá para trabalhar também com aplicações stateful utilizando volume com deployment não dá dá dá para a gente fazer isso sem problema nenhum mas tem casos em que eu preciso não só trabalhar com persistência de dados com volume ou com aplicações stateful, mas eu também preciso escalar as minhas aplicações que precisam de uma persistência de informação, de uma persistência de dados, mas eles precisam de volumes individuais que quando a gente trabalhou com um volume no depoimento todas as réplicas elas vão acessar o mesmo volume a mesma base de dados na mesma persistência de informação quando a gente trabalha com o stateful set é diferente cada réplica vai ter o seu próprio volume, vai ter a sua própria persistência de arquivos.

**[01:31]** E não só isso, mas o Stateful Set escala de uma forma mais controlada. Quando eu aumento a quantidade de réplicas, ele não vai fazer da forma louca que o deployment faz, criando as réplicas em tudo quanto é que é lugar ele vai fazer progressivamente de forma sequencial então o statefulset é utilizado em casos que eu preciso ter uma escala mais controlada das minhas réplicas eu preciso ter volume de persistência em cada um deles de forma individual não de forma compartilhada e também para endereçamento específico de rede cada réplica vai ter o seu próprio endereço de rede por legal Fabrício já entendi aqui um pouco a diferença mas onde é que eu vou utilizar esse cara você vai utilizar principalmente em soluções de banco de dados porque quando a gente escala um banco de dados eu não vou simplesmente criar um número de réplicas e todo mundo persiste no mesmo volume não quando a gente trabalha com banco de dados o banco de dados ele precisa que cada réplica tenha o seu próprio volume só própria base de persistência das informações eu simplesmente escalar diversos processos no mesmo volume, na mesma persistência de informação, eu vou ter concorrência na hora de escrever e cara, vai por mim, dá problema. Então, normalmente o StatefulSet você vai utilizar nesses casos. Escala de aplicações baseada em banco de dados, escalar banco de dados. É claro que cada banco de dados vai ter ali a sua regra de escala e você vai ter que obedecer, simplesmente colocar StatefulSet,

**[03:12]** largar e está tudo certo. Outros casos também podem existir, mas principalmente quando você precisa ter essas características. Volume específico para cada réplica, volume próprio para cada réplica volume próprio para cada réplica escala mais controlada principalmente de forma sequencial e endereçamento de rede para cada uma das réplicas certo vamos ver aqui na prática como funciona o stateful set com exemplo aqui transformando o nginx que tá rodando como deployment num stateful set aí vai ficar mais claro a utilização dele

---

← [CronJob - Prática](../m14-outras-formas-de-deploy/dp06-m14-a08-cronjob-pratica.md) · [StatefulSet - Prática](../m14-outras-formas-de-deploy/dp06-m14-a10-statefulset-pratica.md) →
