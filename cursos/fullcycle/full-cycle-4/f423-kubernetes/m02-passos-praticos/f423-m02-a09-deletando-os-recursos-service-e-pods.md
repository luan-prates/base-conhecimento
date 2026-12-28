---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Passos práticos"
aula: 9
titulo: "Deletando os recursos (service e pods)"
duracao: "00:48"
status: transcrita
conteudo_id: 17811
video_id: "0a2e417f-6295-4abd-9bfe-b1517f719c85"
temas: []
---

# Deletando os recursos (service e pods)

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Passos práticos](f423-m02-passos-praticos.md)

← [Criando um service](../m02-passos-praticos/f423-m02-a08-criando-um-service.md) · [Publicando aplicação no DockerHub](../m03-pratica/f423-m03-a01-publicando-aplicacao-no-dockerhub.md) →

## Transcrição

**[00:00]** E se quiser deletar aqui para economizar recursos no teu cluster, dá um CTRL C aqui para matar o nosso port forward, dá um kubectl delete, menos F, aí eu posso especificar quais arquivos eu vou deletar ou simplesmente passo o diretório inteiro, K8S. Veja que ele deletou, eu tanto faço que posso aplicar ou deletar vários arquivos. Então ele foi lá e deletou todos os nossos deployments e todos os nossos services. Beleza? Então tudo aqui está especificado aqui dentro e ele removeu. Então você dá um kubectl aí. get svc, vai ver que não tem nada, só tem aqui o cluster IP default do próprio Kubernetes, que sempre vai existir, e, oops a tela, get pods, veja que não tem nenhum recurso. No resource found in default namespace.

---

← [Criando um service](../m02-passos-praticos/f423-m02-a08-criando-um-service.md) · [Publicando aplicação no DockerHub](../m03-pratica/f423-m03-a01-publicando-aplicacao-no-dockerhub.md) →
