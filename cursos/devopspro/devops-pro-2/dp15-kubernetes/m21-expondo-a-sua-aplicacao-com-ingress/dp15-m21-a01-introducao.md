---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Expondo a sua aplicação com Ingress Controller"
aula: 1
titulo: "Introduçao"
duracao: "02:10"
status: transcrita
conteudo_id: 157
video_id: "a5c459b3-46fc-490d-b64b-c56ea6bd0cd3"
temas: []
---

# Introduçao

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Expondo a sua aplicação com Ingress Controller](dp15-m21-expondo-a-sua-aplicacao-com-ingress.md)

← [Criando Roles](../m20-falando-sobre-seguranca/dp15-m20-a07-criando-roles.md) · [Instalando o Ingress Controller](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a02-instalando-o-ingress-controller.md) →

## Transcrição

**[00:00]** Lá atrás, quando eu falei sobre service, eu falei sobre o load balancer e o load port, e que eles dois tornam possível acessar externamente os meus pods, os meus serviços. Só que eles são extremamente limitados, porque o load port tem um range lá de IP que é limitado. E o load balancer, sempre que você cria um service load balancer, ele gera um IP lá no meu provedor de nuvem, em que eu estou pagando por isso. Então, se você tiver 10 IPs, você vai pagar os 10 IPs separadamente. Fora que a resolução de roteamento, como eu resolvo essa rota, não existe. Eu não tenho ali um proxy reverso para fazer esse papel quando utilizo o load balance.

**[00:50]** Eu preciso ter esse cara fora do meu cluster Kubernetes. E ainda mais o gerenciamento de chave TLS para habilitar HTTPS. Isso tudo eu tenho que ter fora do cluster Kubernetes, utilizando os meus services load balance e load port. Mas, existe um recurso para resolver isso no Kubernetes, que é o Ingress Controller. O Ingress Controller pega todo esse papel do proxy reverso e traz para o Kubernetes. Aí, todo o redirecionamento que o proxy reverso faz vai para um service interno do tipo cluster IP assim eu só preciso de um service exposto que é o do próprio ingress controller para poder acessar os meus outros serviços os meus outros pods eu tenho um de next eu tenho com eu tenho o hprox eu tenho f5 traffic eu posso escolher qualquer um deles para utilizar inclusive você pode ter mais de um inglês controle rodando no seu curso cobernet aí cara é show show de bola você consegue escolher dependendo da funcionalidade daquela aplicação.

**[02:07]** Vamos dar uma olhada como é que funciona o English Controller no Kubernetes.

---

← [Criando Roles](../m20-falando-sobre-seguranca/dp15-m20-a07-criando-roles.md) · [Instalando o Ingress Controller](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a02-instalando-o-ingress-controller.md) →
