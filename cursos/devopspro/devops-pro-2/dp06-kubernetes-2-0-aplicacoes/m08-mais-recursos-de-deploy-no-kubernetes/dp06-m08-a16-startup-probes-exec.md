---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 16
titulo: "Startup Probes - EXEC"
duracao: "04:02"
status: transcrita
conteudo_id: 719
video_id: "88fad4f4-3e1f-4c3f-8673-5de6b36868a2"
temas: []
---

# Startup Probes - EXEC

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Startup Probes - HTTP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a15-startup-probes-http.md) · [Startup Probes - TCP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a17-startup-probes-tcp.md) →

## Transcrição

**[00:00]** Agora vamos fazer aqui uma alteração para utilizar o exec. Vou fazer aqui a mesma coisa que eu fiz no liveness e no redness. Vou botar aqui o resto .k8s.io barra busybox. Certo? Dessa forma aqui. Vou tirar aqui o... Vou só adicionar aqui o command colocando aqui o barra bin barra sh vou colocar aqui o args para passar aqui o "-c", opa fiz besteira aqui, "-c", passar aqui também o touch, colocando aqui o barra temp, barra health, certo?

**[00:57]** Dessa forma aqui, vou botar aqui o sleep de, vamos de 600 segundos ou melhor vou até fazer o seguinte fazer aqui um pouco diferente eu vou botar aqui um sleep inicial de deixa eu botar aqui 60 segundos e aí sim eu vou fazer o touch para simular que o arquivo não vai estar lá inicialmente aí eu faço aqui o touch aí sim eu nem vou remover aqui o arquivo porque a ideia aqui é só mostrar mesmo esse carinha no start então eu vou botar um slip de 60 segundos depois ele vai colocar aqui o touch depois ele vai fazer aqui o slip certo e aqui eu vou fazer o seguinte eu vou tirar o http get vou botar aqui o exec e aqui no caso eu vou colocar o command certo e vou colocar aqui o barra temp barra health pegar aqui o arquivo pra ficar melhor e eu não fazer nenhuma cagadinha aqui eu vou tirar e a gente vai atualizar esse cara vamos lá vou executar aqui kubectl delete primeiro vai deletar aqui a versão atual certo e agora clube CTL a pai menos f deployment aí eu venho aqui watch clube CTL get pode botar aqui também o depor a gente ver e aí executo a lá ele

**[02:43]** vai estar aqui como Running você vê que ele tá aqui ainda ó como not ready né ele não tá pronto é porque eu ainda não dei o start né desse cara e ainda não está tô depois desse daqui depois do 23 23 não ali 30 segundos mais ou menos ele vai dar bom e aí ele vai ser considerado ali que tá funcionando já vai tá aqui como ready né vamos dar uma olhada deixa ele terminar aqui deixa ele vir aqui com o resultado ainda tá como running ainda não tá como not ready vamos ver ai meu querido, eu botei 60 segundos, não foi 30 segundos. Eu botei 60 segundos. Botei ali 1 minuto.

**[03:29]** Então, estava me antecipando. Beleza, 60. Vamos ver. Ele provavelmente vai fazer o teste em 60, 70. Vamos ver em 70 segundos. Ainda não foi. Ah, agora foi. Está comum. 70 segundos ainda não foi agora foi ela tá comum então tem esse delay na do da verificação e o período de séculos mas ela está como red e aí o livro nesse redness vai ser acionado aqui é logo depois que o startup e entra como positivo então agora vamos ver com tcp

---

← [Startup Probes - HTTP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a15-startup-probes-http.md) · [Startup Probes - TCP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a17-startup-probes-tcp.md) →
