---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Falando sobre Segurança"
aula: 5
titulo: "ServiceAccount e RBAC"
duracao: "01:32"
status: transcrita
conteudo_id: 154
video_id: "7ed266d4-b039-4dbc-87d4-915ce2ffaba4"
temas: []
---

# ServiceAccount e RBAC

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Falando sobre Segurança](dp15-m20-falando-sobre-seguranca.md)

← [NetworkPolicy](../m20-falando-sobre-seguranca/dp15-m20-a04-networkpolicy.md) · [Service Account Exemplo](../m20-falando-sobre-seguranca/dp15-m20-a06-service-account-exemplo.md) →

## Transcrição

**[00:00]** Assim como nós, acessando o Kubernetes, temos nossos acessos e permissões, o pod é a mesma coisa. Só que o pod não utiliza a nossa conta. Ele utiliza uma conta própria que é chamada de Service Account. E o Service Account também precisa de permissões, porque tem aplicações que precisam de alguns recursos a mais de acesso no cluster Kubernetes, como leitura dos pods, leitura dos deployments, listagem e por aí vai. É uma boa prática criar um service account sempre com o mínimo de permissão possível. possível, que assim novamente, eu garanto segurança no meu cluster Kubernetes porque sempre que eu crio um service account vinculado àquele pod ele tem algumas chaves ali dentro do pod que faz com que eu acesse o cluster Kubernetes então, isso tem que ser muito refinado e para fazer esse refinamento, eu utilizo o RBAC que é uma regra de segurança por kubernetes baseadas em roles e rolebinds que na verdade são regras de acesso que eu dou permissões para acessar recursos e o bind vai ligar aquela permissão aquele service account então bora dar uma olhada como é que funciona o service account e o RBAC no Cluster Kubernetes

---

← [NetworkPolicy](../m20-falando-sobre-seguranca/dp15-m20-a04-networkpolicy.md) · [Service Account Exemplo](../m20-falando-sobre-seguranca/dp15-m20-a06-service-account-exemplo.md) →
