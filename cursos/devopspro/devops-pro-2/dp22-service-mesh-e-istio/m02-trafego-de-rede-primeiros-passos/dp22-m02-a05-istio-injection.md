---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Service Mesh e Istio"
modulo: "Tráfego de Rede - Primeiros Passos"
aula: 5
titulo: "Istio Injection"
duracao: "06:21"
status: transcrita
conteudo_id: 1396
video_id: "4f7a990b-56d2-481c-9feb-8605d3d8138b"
temas: []
---

# Istio Injection

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Service Mesh e Istio](../dp22-service-mesh-e-istio.md) › [Tráfego de Rede - Primeiros Passos](dp22-m02-trafego-de-rede-primeiros-passos.md)

← [Aplicação de Exemplo](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a04-aplicacao-de-exemplo.md) · [Destination Rule](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a06-destination-rule.md) →

## Transcrição

**[00:00]** Vamos lá, vamos começar então aqui a implementar as funcionalidades do issue. Mas antes da gente ir lá para o destination rule e também para o virtual service, eu quero mostrar um detalhe muito importante para você e preste atenção mesmo porque porque é algo que gera muita dúvida e muitas vezes você pode estar testando aí a sua aplicação, colocando a sua aplicação com issue, não vai estar funcionando, e você, putz, mas caraca, eu vi lá no curso do Fabrício, como é que faz e tal, e você não se atentou a esse detalhe. Vamos dar uma olhada aqui de novo na aplicação, o Bookinfo rodando. Vou executar aqui, ó, kubectl, get all, para a gente ver aqui tudo executando. Poderia até ser o pod, mas tudo bem. Aqui, ó, Se você executar o Kubectl get all e observar os seus pods em execução, o detail, o product page, o rating e por aí vai, você vai ver que no ready está aqui 1 barra 1.

**[01:02]** Só para a gente revisar o que é esse Ready. O Ready mostra quantos containers eu tenho em execução no meu POD e quantos eu tenho prontos, que estão já preparados para receber o Workloads, já estão processando informações. E, olhando aqui, eu só tenho um container em cada pod. Pô, Fabrício, mas espera aí. A gente não vai trabalhar com o issue utilizando o modo sidecar? Cadê o sidecar? Cadê o envoy ali atuando como data plane, atuando ali no redirecionamento de rede? Pois é, por padrão, quando você faz a instalação do Istio no seu ambiente Kubernetes, ele não vai injetar automaticamente o pod como sidecar, o envoy dentro dos seus pods. Para que isso aconteça, você precisa definir que esse seu namespace, ou seja, a configuração é feita por namespace, Você precisa definir que esse namespace vai trabalhar injetando o Envoy dentro dos pods. E como é que isso é feito? Através de uma label que você insere no seu namespace. Então, toda vez que você quiser habilitar o Istio no seu namespace, você vai ter que fazer isso.

**[02:24]** E aí isso é legal porque você consegue, no mesmo cluster Kubernetes, separar aplicações que utilizam o ish e aplicações que não utilizam o ish. E aí você consegue ter mais controle. Vamos ver aqui a label. Eu vou executar aqui o kubectl label, que é o comando para adicionar e gerenciar labels, namespace, que eu vou trabalhar com o namespace. Vou pegar aqui o namespace que eu estou utilizando, No caso, eu estou utilizando o namespace default, certo? E qual é a label que eu preciso colocar aqui? Qual é o elemento chave-valor? Você vai adicionar aqui a label com a chave issue-injection. Issue-injection é a chave que vai definir se esse namespace está habilitado ou não para ser configurado ali com o issue com o sidecar. E aí, no caso aqui, eu vou botar issue traço injection, certo? E aí eu vou colocar aqui enable, né? No caso, enable. E executo aqui.

**[03:30]** Beleza. Ah, o meu namespace agora, ele tem essa label definida. Então, agora, o meu ambiente ali, o meu namespace, toda vez que eu criar um novo pod, ele vai injetar automaticamente o sidecar. Se eu executar aqui agora, kubectl get pod, você vai ver que, pô, não mudou nada, Fabrício. Ainda tem ali o pod com um container só. Por que isso? porque quando eu faço essa alteração, ela vai ser aplicada nos próximos pods que forem criados, porque isso vai alterar o Admission Controller do Kubernetes. O Admission Controller vai atuar somente quando tem a requisição de criação do pod, do recurso lá no meu cluster, e aí ele vai analisar, vai ver que está habilitado e vai injetar. Então, para eu agora ter toda a minha aplicação aqui utilizando esse sidecar, eu executo cubectl delete pod, para deletar os pods, aí eu vou botar aqui um traço traço all e aí dessa forma ele vai deletar todos os pods que eu tenho aqui agora em execução e vai recriar porque eu tenho aqui o deployment replica 7 gerenciando, ele vai recriar para mim. Então, dou um clear aqui, cubectl, get pod, olha lá, olha como é que já mudou. Eu tenho agora dois containers em cada pod. Se eu pegar aqui o pod do detail, por exemplo, e executar cubectl describe pod, colocando aqui o nome, eu vou ver aqui nos containers, vou ver que tem o container id aqui, ó, examples-bookinfo-details, que é o que a gente está utilizando aqui para o container mesmo da aplicação, e se eu subir aqui mais um pouquinho, vamos lá, aqui ó,

**[05:28]** eu tenho um outro container que é o proxy v2 1.27.3. Então agora ele está injetando aqui o Envoy como sidecar aqui nos meus pods. Então de novo, Preste atenção nesse detalhe, é um detalhe importante, é o que vai fazer a diferença se o seu Service Mesh, a sua malha de serviço, vai funcionar corretamente ou não vai funcionar corretamente. Então você precisa se atentar. Se você vê que não está criando junto o Envoy, dá uma olhada no seu namespace, vê se ele está lá com Istio Injection igual a Enable, para você garantir que vai estar tudo funcionando corretamente.

**[06:14]** Então, entendido isso, vamos agora trabalhar com o Destination Rule.

---

← [Aplicação de Exemplo](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a04-aplicacao-de-exemplo.md) · [Destination Rule](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a06-destination-rule.md) →
