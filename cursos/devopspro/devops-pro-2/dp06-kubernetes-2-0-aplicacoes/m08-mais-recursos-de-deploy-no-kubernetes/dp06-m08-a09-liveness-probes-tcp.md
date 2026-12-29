---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 9
titulo: "Liveness Probes - TCP"
duracao: "02:34"
status: transcrita
conteudo_id: 712
video_id: "3a80e108-d34d-421e-9f7f-f8f0bd55861a"
temas: []
---

# Liveness Probes - TCP

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Liveness Probes - EXEC](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a08-liveness-probes-exec.md) · [Readiness Probes - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a10-readiness-probes-introducao.md) →

## Transcrição

**[00:00]** Por último aqui, nós vamos ver o TCP. O TCP vai ficar pingando ali uma porta TCP e caso tenha resposta, vai funcionar também. Então, a ideia aqui é mudar do ESEC para o TCP. Vou botar aqui. No caso aqui, eu vou botar TCP socket. tcp socket certo e eu só defino aqui a porta que eu vou utilizar aqui para enviar a chamada no tcp é aqui no caso eu vou mudar aqui também vou tirar aqui esse cara e vou mudar aqui a imagem pra goprox que ele vai ali é responder a porta 8080 certo? mas aqui você vê que o resto é a mesma coisa então agora ah, container port aqui também muda vou botar 8080 e aí eu atualizo aqui cadê?

**[01:03]** kubectl apply menos f deployment aqui ele vai E aí eu atualizo aqui, cadê? Cube CTL, apply, menos F, deployment. Aqui ele vai mudar. Eu vejo aqui, Cube CTL, get pods. Ele aqui, no caso, ele vai ficar rodando constantemente, né? Ele vai sempre funcionar. Ele não vai reiniciar porque vai estar sempre tendo a requisição. Mas, se eu mudar aqui por exemplo tcp socket de 80 para 81 81 aí ele vai ficar restartou aqui, já teve um restart, vai começar a ter uma porrada, porque ele nunca vai bater, aí vai entrar em crash loopback, depois a gente vai entender mais sobre esse ciclo de vida, o que é esse crash loopback off, mas aí ele não vai funcionar porque nunca vai ter a resposta certo então o tcp o ajuste também é bem pequeno é só botar aqui o tcp socket o http é que tem ali mais configurações porque é uma chamada numa porta o exec também é porque você vai colocar ali é execução de uma linha de comando mas o tcp é realmente o mais simples e todos os parâmetros do init o period, o fail, o success e o timeout também vão funcionar aqui

---

← [Liveness Probes - EXEC](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a08-liveness-probes-exec.md) · [Readiness Probes - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a10-readiness-probes-introducao.md) →
