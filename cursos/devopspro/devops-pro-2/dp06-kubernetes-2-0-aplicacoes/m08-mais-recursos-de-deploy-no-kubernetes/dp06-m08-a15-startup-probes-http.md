---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 15
titulo: "Startup Probes - HTTP"
duracao: "03:02"
status: transcrita
conteudo_id: 718
video_id: "3ebb8bf2-65c2-46d1-afd1-80b1ccd1f5ce"
temas: []
---

# Startup Probes - HTTP

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Startup Probes - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a14-startup-probes-introducao.md) · [Startup Probes - EXEC](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a16-startup-probes-exec.md) →

## Transcrição

**[00:00]** Vamos lá, como eu fiz aqui nos outros exemplos, tenho o cluster Kubernetes, aqui você pode utilizar qualquer um, e aqui eu tenho também o pod já rodando da aplicação sem o startup probe, certo? Então, aqui é o simulador do caos, a versão web dele aqui, e para adicionar aqui o startup probe, mesma coisa que a gente fez com o liveness e o redness, mas tem uma diferençazinha, certo? Porque como ele funciona só no início, a gente consegue ajustar aqui algumas coisas mais focadas nele. Aqui no startup, eu vou botar aqui o HTTP get, da mesma forma que eu fiz antes certo e agora eu vou fazer o seguinte mesma coisa a porta vai ser a 3000 né aqui a porta 3000 o path aqui eu posso colocar até o próprio health não posso colocar aqui o barra health beleza não tem problema nenhum opa aqui certo e agora eu vou fazer um pouquinho diferente eu vou botar aqui o fail né E aí eu vou ele tolera 10 falhas e um mais ou menos 300 segundos,

**[01:47]** que dá aproximadamente 5 minutos, certo? Porque eu vou ter uma tolerância de 30 falhas, vou ter aqui um período de 10 segundos de intervalo, ele vai tentar aqui por 5 minutos, certo? Então, lembrando que caso de positivo ele já considera que está todo e aí segue aqui a aplicação executando com o livro rednei sendo testado então se eu verificar aqui na seu de aqui um uma placa do ctr a play menos f de apoio a mente ele já vai fazer aqui direto já fez aqui a configuração ctrl get pod como o start da minha aplicação é muito rápido né ele vai começar aqui é também rapidinho ela já tá aqui ele já considerou e ele vai fazendo aqui o teste do Evenness e do Readiness, certo?

**[02:46]** Então, para configurar no modo HTTP, você vai fazer dessa forma. E aí, basicamente, você vai mexer aqui no Period Seconds e no Fail, certo? Não faz tanto sentido você mexer aqui nos outros parâmetros, no caso do Startup.

---

← [Startup Probes - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a14-startup-probes-introducao.md) · [Startup Probes - EXEC](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a16-startup-probes-exec.md) →
