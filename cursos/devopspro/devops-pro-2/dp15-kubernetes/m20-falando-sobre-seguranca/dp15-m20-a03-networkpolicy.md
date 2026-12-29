---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Falando sobre Segurança"
aula: 3
titulo: "NetworkPolicy"
duracao: "01:08"
status: transcrita
conteudo_id: 152
video_id: "1df745c5-8dc0-49d2-bc91-c060aa55e024"
temas: []
---

# NetworkPolicy

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Falando sobre Segurança](dp15-m20-falando-sobre-seguranca.md)

← [WaveNet no Kind](../m20-falando-sobre-seguranca/dp15-m20-a02-wavenet-no-kind.md) · [NetworkPolicy](../m20-falando-sobre-seguranca/dp15-m20-a04-networkpolicy.md) →

## Transcrição

**[00:00]** Os pods, por padrão, se comunicam entre si tranquilamente. Eu não tenho problema nenhum com isso. A gente viu até exemplos de pods em outro namespace se comunicando com outros através dos services. E isso nem sempre, ou melhor, isso não é seguro. Você tem que limitar essa comunicação. Porque vamos imaginar que alguém invade a sua aplicação e tem acesso àquele pod. Dá para acessar os outros serviços do Cluster Kubernetes tranquilamente, só sabendo o endereço certo. Para garantir mais segurança em relação a esse tráfego, existe o Network Policy. em relação a esse tráfego, existe o Network Policy.

**[00:51]** O Network Policy torna possível criar regras de comunicação entre os seus pods. Assim, você bloqueia quem não tem que ser acessado e você também consegue liberar só quem precisa acessar algum recurso. Então, bora dar uma olhada como é que funciona o Network Policy.

---

← [WaveNet no Kind](../m20-falando-sobre-seguranca/dp15-m20-a02-wavenet-no-kind.md) · [NetworkPolicy](../m20-falando-sobre-seguranca/dp15-m20-a04-networkpolicy.md) →
