---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "O Ciclo de Vida de um Pod"
aula: 3
titulo: "Post Start e Pré Stop"
duracao: "06:51"
status: transcrita
conteudo_id: 125
video_id: "16fa8629-4ace-4e7c-8952-2b9ba101173f"
temas: []
---

# Post Start e Pré Stop

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [O Ciclo de Vida de um Pod](dp15-m16-o-ciclo-de-vida-de-um-pod.md)

← [Signal SIGTERM e Signal SIGKILL](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a02-signal-sigterm-e-signal-sigkill.md) · [Init Container](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a04-init-container.md) →

## Transcrição

**[00:00]** Com a intenção de melhorar o tratamento do ciclo de vida dos containers, o Kubernetes possui dois recursos que são uma tremenda mão na roda e podemos configurar no manifesto do nosso pod, o POST START e o PRE STOP HOOK. O POST START é disparado em paralelo, após o processo de inicialização do container. Mas mesmo sendo disparado em paralelo, é preciso um retorno positivo do POST START para o container sair do estágio WAITING. E tem mais, se retornar um erro, o container é encerrado. Você pode usar o POST START para postergar o início do container ou verificar se está tudo certo antes de mudar o estado do container para RUNNING. Ele é muito útil na inicialização. É possível disparar o post-start de duas formas diferentes.

**[00:47]** Com o exec, que ele executa um comando no container, ou http-get, que vai fazer uma chamada get em alguma URL. Já com o pré-stop, é disparado no momento antes do siterm. Você pode usar ele caso você não tenha acesso ao siterm term mas também é possível usar o exec e o http get para disparar bora dar uma olhada nesses dois como exemplo vamos lá a nossa API especificamente ela não tem nenhum comportamento para o post start ou pré-stop então eu vou pegar aqui um exemplo de uma aplicação nginx e vou colocar um life cycle aqui e ver o comportamento dele conforme eu vou criando e deletando novos pods aqui já tenho o arquivo né vocês já estão cansados de ver essa estrutura então não há necessidade de fazer do zero novamente peguei aqui esse cara aqui de exemplo vou colocar também lá na plataforma e vocês podem utilizar como base botar aqui ó life cycle e vou colocar aqui o comando no caso vou fazer um call com um serviço aqui que recebe o webhooks de um amigo meu vocês podem utilizar também e aqui ó tá aqui poxa de boa http://pro.herokuapp.com .com Barra dump Opa

**[02:45]** Barra Life Cycle Start Beleza, agora vou copiar esse cara Vou copiar esse montinho aqui Vou colocar o pré-stop E vou simplesmente Colar aqui e mudar para stop beleza tá aqui criado o meu life cycle e eu vou executar kubectl apply f enginex criou aqui vamos dar uma olhada cubctl get pods tá lá ó rodando uma boa vamos entrar aqui no life cycle aqui ó tá aqui a requisição que eu fiz no meu aqui de post-start. Agora, eu vou fazer o seguinte, eu vou deletar esse pod e o que que vai acontecer? Ele vai entrar com uma requisição no que ele vai executar o lá no porque eu vou tá matando um pod e vai entrar outro no porque ele vai tá criando um outro pode vir aqui ó pode executo aqui ó deletor vou dar uma olhada aqui e só tá com o stop, vamos abrir o stop, olha lá, tá com o

**[04:26]** stop aqui, o stop aconteceu, ó, vinte e um e cinquenta e sete segundos. Ah, deixa eu fazer um refresh. Aqui ó, aqui ó, tem dois e no caso ó5010 então foi logo em seguida certinho como esperado agora eu vou limpar esse cara vou limpar ele aqui também vou deletar esse deployment deixa eu deletar esse deployment aqui ó bota aqui delete ele vai no stop ter mais um lá vamos dar uma conferida novamente ok eu vou criar aqui com duas réplicas colocar dois vou aplicar ele vai ter que ter dois no start vamos lá, está com dois no start certinho no stop não tem nada se eu vier aqui ó colocar por exemplo 3 ele vai entrar mais um no start aqui beleza aqui no start mais um e aqui ó kubectl get pods tem 3, se eu colocar aqui 2, colocar aqui 1 na verdade e aplicar ele vai baixar aqui vai matar os containers e vai ficar com 2 lá no stop, aqui ó certinho de boa, Então é assim que funciona o Lifecycle com o post start e o pré-stop. É bem

**[06:32]** simples realmente trabalhar, mas que dependendo da sua aplicação te dá um ganho violento aí em gestão de comportamento da sua aplicação. Você pode no caso criar uma aplicação que fecha conexões que libere recursos tudo isso de forma bastante controlada

---

← [Signal SIGTERM e Signal SIGKILL](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a02-signal-sigterm-e-signal-sigkill.md) · [Init Container](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a04-init-container.md) →
