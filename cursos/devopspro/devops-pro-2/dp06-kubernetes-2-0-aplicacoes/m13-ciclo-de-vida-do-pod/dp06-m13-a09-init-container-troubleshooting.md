---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ciclo de Vida do Pod"
aula: 9
titulo: "Init Container - Troubleshooting"
duracao: "03:02"
status: transcrita
conteudo_id: 803
video_id: "e613704c-119a-468b-a93c-36d2108e2f04"
temas: []
---

# Init Container - Troubleshooting

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ciclo de Vida do Pod](dp06-m13-ciclo-de-vida-do-pod.md)

← [Init Container - Implementação](../m13-ciclo-de-vida-do-pod/dp06-m13-a08-init-container-implementacao.md) · [Introdução](../m14-outras-formas-de-deploy/dp06-m14-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, show de bola. O init container ajuda bastante na hora de inicializar as nossas aplicações. Mas, como ele é um container também, ele pode dar ruim. Pode dar problema na hora de executar o init container também. E agora, como é que você vai fazer para saber o que está acontecendo? Vou te dar uma dica aqui. Você pode vir aqui, kubectl get pod. E pegar aqui o seu pod, que está em execução. pode e pegar aqui o seu pode que tá em execução e executar ele aqui ó, kubectl get pod menos o, opa, botar aqui get pod o nome, né, do pod menos o e emul. E aí a gente consegue ver aqui em status, ó, o status do init container. A gente consegue ver como é que foi a execução. Agora vamos fazer o seguinte, eu vou botar aqui algo errado, certo? E vou fazer o seguinte, vou dar um clear aqui e executar kubectl apply-f deployment. E aí ele vai alterar aqui, ó, beleza?

**[01:04]** kubectl get pod, ó lá, ó, f deployment e aí vai alterar aqui ó beleza clube CTR get pode a lá ó eu tô com pode aqui vamos ver aqui agora que que vai aparecer nesse aqui clube CTR get pode menos ó e é mal ele vai mostrar aqui ó um status diferente é que a unid container status cadê aqui o status dele, aqui ó, ele tá com erro, ele deu erro aqui na execução, então aqui, quando eu tô executando o meu pod, eu posso ter diversos status aqui no init container, eu posso ter esse status de erro, na hora que ele tá aqui executando e dá erro eu tenho aqui ó o Crash loopback off ou seja ele tá reiniciando várias vezes ele tá dando erro várias vezes eu tenho o paging que é igual o a execução no meu pode quando eu não consigo executar ele porque ainda tá pendente eu tenho a inicialização ou running quando ele tá em execução e eu também tenho ali o inicial que é o init quando ele está em execução. E eu também tenho ali o inicial, que é o init, quando ele me mostra quantos containers eu tenho para inicializar e quantos já foram executados.

**[02:10]** Eu vou colocar a tabela aí junto, aqui na plataforma, junto com o link também da documentação do Kubernetes. E um outro ponto que eu quero mostrar para você aqui é o seguinte. Se eu executar aqui agora o kubectl logs e colocar aqui o meu pod, ele vai dar erro aqui falando que, cara, ele não inicializou aqui o meu container, ele não foi inicializado. Se eu quiser ver o problema específico do meu container de inicialização, eu vou ter que colocar aqui o logs junto com o nome do container, que no caso aqui é o start. junto com o nome do container, que no caso aqui é o start. Então, eu vou colocar aqui start. Ele mostra para mim o output do meu container de inicialização. Então, essas são duas dicas que eu quero te dar para você resolver e identificar problemas aqui na inicialização do seu pod com o init container.

---

← [Init Container - Implementação](../m13-ciclo-de-vida-do-pod/dp06-m13-a08-init-container-implementacao.md) · [Introdução](../m14-outras-formas-de-deploy/dp06-m14-a01-introducao.md) →
