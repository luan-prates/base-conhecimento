---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 17
titulo: "Startup Probes - TCP"
duracao: "01:44"
status: transcrita
conteudo_id: 720
video_id: "93c4194e-8813-4790-a699-67ef6048c263"
temas: []
---

# Startup Probes - TCP

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Startup Probes - EXEC](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a16-startup-probes-exec.md) · [Boas práticas para Labels e Annotations](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a18-boas-praticas-para-labels-e-annotations.md) →

## Transcrição

**[00:00]** e no caso aqui do tcp com startup é o mesmo esquema eu vou vir aqui vou mudar aqui para registro.k8s.io barra goproxy certo e eu vou colocarar aqui o 8080 e aqui no caso mesma coisa tcp opa vou botar aqui ó tcp socket vou botar a porta 8080 e aí ele vai ter aqui o mesmo comportamento vem aqui com CTR vou fazer aqui um delete certo depois eu executo aqui o apply e aí ele vai funcionar logo de cara é claro né porque ele já vai estar ali funcionando aí já vai disparar ali na 8080 ver aqui ó ele já tá rodando aqui eu já tá como o running e se eu trocar aqui para 8181 ele vai ficar ali é terno até o momento em que ele vai puxa aplicação não conseguiu ser inicializada aqui ó está como o running aqui vai ficar como zero direto porque ele vai sempre bater ali na porta e não vai ter resposta porque eu coloquei a porta errada e é assim que você configura no TCP todos eles na configuração basicamente são muito parecidas mas cada um deles tem objetivos diferentes e aqui no startup você vai acabar aqui mexendo só com o parâmetro do fail e do period seconds

---

← [Startup Probes - EXEC](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a16-startup-probes-exec.md) · [Boas práticas para Labels e Annotations](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a18-boas-praticas-para-labels-e-annotations.md) →
