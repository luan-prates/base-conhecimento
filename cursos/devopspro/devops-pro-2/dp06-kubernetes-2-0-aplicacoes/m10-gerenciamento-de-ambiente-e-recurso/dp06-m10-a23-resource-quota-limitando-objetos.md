---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 23
titulo: "Resource Quota - Limitando Objetos"
duracao: "08:47"
status: transcrita
conteudo_id: 754
video_id: "e5e31365-00bc-41d0-8beb-b7ad865917cc"
temas: []
---

# Resource Quota - Limitando Objetos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Resource Quota - Limitando Recursos](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a22-resource-quota-limitando-recursos.md) · [Dicas e Boas Práticas](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a24-dicas-e-boas-praticas.md) →

## Transcrição

**[00:00]** A outra forma que eu posso utilizar o Risto Ciclota é para limitar uma quantidade de objetos no namespace. Aqui eu fiz a limitação relacionada a recurso computacional. Agora eu vou te mostrar como fazer essa limitação de objeto. Eu vou fazer o seguinte. Primeiro eu vou deletar aqui tudo. A gente vai começar aqui do zero. CTL delete menos F, e aí eu coloco aqui o ponto para ele deletar tanto o deployment quanto o resource quota, e a gente vai criar agora um resource quota baseado em quantidade de objetos. Eu vou comentar aqui esse YAML, certo? Não vou utilizar. E pra fazer aqui a criação eu utilizo a mesma estrutura deixa eu pegar aqui na a parte inicial certo e eu vou colocar aqui para começar a criar aqui o nosso isso se corta vou deixar aqui dessa forma aí fica mais organizado e aí eu vou botar aqui é contador de objetos contador objetos que eu limito aqui os objetos aqui a estrutura do riso se corta é a mesma que só se corta metadatas pec o hard e pra limitar a quantidade de objetos que eu vou fazer eu vou colocar aqui o objeto que eu quero limitar como por exemplo é pode e aí eu coloco a quantidade deixa eu especificar que uma quantidade eu vou botar aqui quatro pode certo e aí dessa forma eu já vou ter aqui a limitação de quatro pode lembrando que eu tenho que botar aqui

**[01:42]** uma string por mais que seja número eu tenho que botar aqui uma string. Por mais que seja número, eu tenho que botar aqui como uma string. Então aqui eu já vou começar a trabalhar com restrição de objetos. Se eu colocar aqui, por exemplo, três réplicas e aplicar aqui, cubectl apply menos f. Deixa eu botar aqui primeiro o cota, certo ele já aplicar lembrando que eu tenho que sempre colocar isso logo de cara e aqui eu vou colocar o deployment ele vai criar aqui e seu ver aqui ó como CTL get pode falar eu vou ter três aqui rodando beleza que eu botei três. Agora, se eu colocar aqui seis réplicas, dessa forma aqui, ele não vai deixar.

**[02:29]** Independente de ter recurso ou não, ele não vai deixar. Por quê? Porque eu botei no resource quota a limitação de objetos. Então, se eu vir aqui, get pod, só tem um 4, que foi a quantidade que eu especifiquei se eu vir aqui com o bctl get resource cota e olhar aqui ó ele diz a quantidade que eu tenho é de limites eu tenho quatro pods aqui como limite e aí eu posso cara explodir isso aqui pra vários objetos diferentes eu Eu posso colocar aqui os services, posso colocar aqui uma quantidade de, sei lá, dois services apenas, lembrando que tem que ser string, faz certo que dá certo. Eu posso colocar o persistente volume claim, que a gente vai ver depois sobre persistência, sobre volume.

**[03:20]** Posso limitar aqui a quantidade de secrets, posso colocar aqui que eu só posso ter três secrets posso definir aqui também config maps definir aqui a quantidade limitada de config maps posso botar aqui que eu só aceito quatro config maps é posso botar aqui é a serviços do tipo ou de balança posso falar que olha eu só quero aqui é 2 ou de balanças e vai imitar aqui pra dois e esse caso aqui inclusive é muito interessante quando eu quero o garantir que eu não vou gastar muito com o ip, porque toda vez que eu trabalho com Service Load Balance, eu estou gastando com IP público.

**[04:08]** Então, putz, eu quero limitar isso, eu não quero criar Load Balance. Você vai lá e consegue fazer isso para não criar IP público e gastar demais com Cloud. Eu posso colocar aqui também, e aí é um pouquinho diferente, Eu posso colocar aqui também, e aí é um pouquinho diferente, eu posso botar aqui, opa, botar aqui, count deployments.apps, e definir aqui a quantidade, que no caso aqui vai ser 2. Deixa eu botar aqui de novo, botar aqui string. E aí eu posso fazer a mesma coisa para deployment, posso botar para réplica 7 e por aí vai. Dessa forma eu consigo restringir os objetos. Vamos aplicar aqui e ver esse cara funcionando. Cube CTL, Apply, menos F, Deployment.

**[04:58]** Se eu aplicar aqui, ele vai deixar dessa forma. Agora vamos fazer o seguinte eu vou criar aqui é outros deployment não vou eu vou botar aqui a mesma coisa vou botar aqui um vou botar aqui é dois no caso eu coloquei quantos deployment botei restrição de dois deployment se eu aplicar aqui, ó, kubectl apply-f, aí eu vou botar aqui tudo, né? Ah, no caso eu tenho que aplicar primeiro, né? Kubectl apply, cota, opa, faz certo que dá certo, né? Bota aqui, cota, vamos lá, configurou. Aí se eu aplicar aqui, ó, vou botar aqui pra ele pegar todos os arquivos ele vai criar aqui e vamos ver o que que vai acontecer o cubctl get deploy certo aqui ó ele só criou web e web 2 o outro web web 1 aqui que eu coloquei ele não criou não criou porque porque eu coloquei ali a restrição de objetos não coloquei aqui que só podem dois deployments se eu colocar aqui três deployments deixa eu colocar aqui de novo colocar aqui dá um apply aqui, agora kubectl get deploy agora ele criou a lá mas ele não criou os pods porque porque eu coloquei restrição de pod se eu colocar aqui é só tirar aqui a restrição dos pods

**[06:39]** vamos ver o que que vai acontecer aqui ó cheguei aqui a restrição dos pods vou aplicar aqui primeiro o cota certo e aí agora vou aplicar tudo ele vai lá vai, porque eu não fiz aqui a criação novamente. Eu vou fazer o seguinte. Eu vou deletar, clubectl, delete-f. Lembrando, tá vendo? Eu tenho que sempre levar em consideração que ele vai só aplicar isso depois do momento em que eu realmente aplico ali o resource quota então aqui, apply, menos f, quota, vou botar aqui de novo, kubectl, apply, menos f aí eu tenho que botar tudo, aí ele vai criar tudo de novo, beleza, CUBCTL, GET, POD, e começa a criar.

**[07:45]** Só que, tem um ponto bem legal, aqui, eu coloquei que eu posso ter dois services e dois services do tipo load balance. Se eu vir aqui, CUBCTL, GET, SVC, eu não tenho aqui, mais no service criado. Deixa eu ver se eu tenho o service criado, na verdade. Aqui eu tenho certo se criar na verdade aqui eu tenho certo web a colocar o nome aqui também né vai certo que dá certo aqui ó vou botar aqui web não botar aqui o web também certo e aqui eu vou executar o ap para ele criar ali ó, olha lá ele dá erro e fala não pode criar porque porque excede aqui a cota de objetos então eu posso sempre trabalhar com o resource cota para definir recurso computacional dessa forma aqui ou o número de objetos e aí você que decide

---

← [Resource Quota - Limitando Recursos](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a22-resource-quota-limitando-recursos.md) · [Dicas e Boas Práticas](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a24-dicas-e-boas-praticas.md) →
