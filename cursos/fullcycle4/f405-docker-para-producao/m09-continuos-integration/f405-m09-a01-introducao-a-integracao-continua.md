---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Continuos Integration"
aula: 1
titulo: "Introdução a integração contínua"
duracao: "03:46"
status: transcrita
conteudo_id: 16847
video_id: "e88788b0-7ff1-4961-8edc-d86ec9e19217"
temas: []
---

# Introdução a integração contínua

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Continuos Integration](f405-m09-continuos-integration.md)

← [Policies e health scores](../m08-docker-scout/f405-m08-a13-policies-e-health-scores.md) · [Sobre o Github Actions](../m09-continuos-integration/f405-m09-a02-sobre-o-github-actions.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos iniciar um novo capítulo que será sobre Continuous Integration, ou integração contínua. Na verdade, mais conhecido como CI. Este curso não é voltado para ensinar fundamentos ou os pilares da integração contínua, mas o assunto está totalmente conectado com a ideia do curso, que é o Docker para produção. Então, nós vamos implementar, neste capítulo, uma integração contínua, porque o resultado dela vai ser produzir o novo artefato do software, ou seja, a imagem Docker da nova versão que se quer colocar em produção. Neste capítulo, vamos reunir todos os fundamentos e pilares já abordados até aqui. Nós vamos aproveitar todos os assuntos que foram abordados em todas as aulas de todos os capítulos, fechando o arco final, para que depois falemos sobre o Docker funcionando de fato em produção, porque nós teremos várias possibilidades. A integração contínua faz parte do DevOps.

**[01:12]** que significa development mais operações. A ideia é unir o time de desenvolvimento com o de operações, permitindo que o ciclo de desenvolvimento do software, que vai do planejamento, codificação, testes, deploy e monitoramento, aconteça de forma automatizada, rápida e confiável. A ideia é que cada nova mudança no software seja validada automaticamente, reduzindo erros e aumentando a qualidade da entrega. Aqui nós temos o ciclo infinito do DevOps, que envolve o CI e CD, ou CD e CI. Teremos primeira integração contínua para depois ter o deploy contínuo, ou continuous delivery.

**[02:07]** O CI envolve essa etapa que está aqui à direita, que significa planejar os novos requisitos, as novas mudanças, correções ou qualquer coisa que seja, realizar a codificação, depois gerar esse novo artefato do software, realizar os testes, validações, análises de vulnerabilidade, enfim, fazer todo o processo necessário para que possamos ter aqui na quinta etapa o release, que vai ser esse artefato final que já está preparado para ir para a produção. Então, a integração contínua, o objetivo final é gerar a nova release, passando por toda essa esteira do CI, chamamos assim. Então, no deploy contínuo, faremos a preparação do ambiente, todas as configurações necessárias para que essa nova release entre ali em produção. Depois, fazendo o ciclo reiniciar. Então, não para. Planejamos, fazendo todo o processo, tem a nova release, faz o deploy, monitoramos e vamos seguindo. Então, o CI será importante justamente para que nós apliquemos esses conceitos aprendidos aqui no curso, gerando essa release final. Nós vamos ver na prática como aproveitar todos esses conceitos para gerar uma release confiável e com qualidade.

---

← [Policies e health scores](../m08-docker-scout/f405-m08-a13-policies-e-health-scores.md) · [Sobre o Github Actions](../m09-continuos-integration/f405-m09-a02-sobre-o-github-actions.md) →
