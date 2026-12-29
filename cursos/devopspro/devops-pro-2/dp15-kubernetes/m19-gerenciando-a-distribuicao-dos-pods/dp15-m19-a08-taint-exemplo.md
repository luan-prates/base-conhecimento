---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Gerenciando a distribuição dos Pods"
aula: 8
titulo: "Taint Exemplo"
duracao: "11:01"
status: transcrita
conteudo_id: 148
video_id: "5ee2f7bf-2cda-4952-9278-ae5e8e18554f"
temas: []
---

# Taint Exemplo

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Gerenciando a distribuição dos Pods](dp15-m19-gerenciando-a-distribuicao-dos-pods.md)

← [Taint e Tolerations](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a07-taint-e-tolerations.md) · [Node MasterTaint](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a09-node-mastertaint.md) →

## Transcrição

**[00:00]** Olhando os conceitos de pod-affinity e pod-anti-affinity, dá pra gente melhorar um pouquinho esse deploy da nossa API. Porque como eu tenho o MongoDB e a minha API, eu quero criar uma regra de afinidade com o MongoDB. Assim eu vou ter pelo menos uma réplica de anti afinidade, porque aí eu garanto que os pods eles vão ser replicados em nós diferentes. Claro eu vou colocar isso como opcional, eu tenho que colocar isso como opcional, porque não pode ser obrigatório. Porque caso eu tenha que ter uma outra réplica no mesmo nó, eu posso deixar passar numa boa que é melhor eu ter mais uma réplica no mesmo nó do que não esquerdular ele por isso é preferencial então vou alterar aqui o deployment para utilizar o pod anti-affinity ou affinity deixa eu pegar aqui vou criar a regra a minha tentação aqui e eu vou colocar primeiro o pode afim de aí eu vou colocar no caso que foi e eu vou colocar colocar aqui o peso dele o peso dele vai ser no caso 1 porque eu quero que ele tenha menos prioridade do que a replicação a distribuição das minhas APIs a afinidade com o Mongo

**[01:40]** tem um peso menor então vou botar aqui edit opa botei errado aqui no caso um Vou colocar aqui pod-affinity-turn. Topology aqui vai ser kubernetes.io barra hostname. E eu vou colocar aqui o meu label selector. O match expressions. Aqui. No caso vai ser o app colocar aqui o app pegar o nome desse cara no caso é o mongodb o perito botar aqui essa indentação ok agora como eu vou criar o anti-affinity e a estrutura

**[03:21]** é basicamente a mesma, só muda aqui em cima o nome no caso vai para anti-affinity, eu vou copiar esse cara e Vou pegar aqui Ok, aqui no caso vai ter pelo 2 AppIn No caso aqui eu vou utilizar a API Vou botar essa ali porque eu quero Um antiafinidade com ele mesmo ok, tão simples quanto isso aqui, agora eu aplico, kubectl apply f, opa, r e aplica esse cara e aplica esse cara e vai criar aqui beleza pubctl get pods tá lá ó os dois estão rodando vamos dar uma olhada com mais detalhes o aid aqui ó estão no mesmo nó utilizando o mesmo nó porque como eu só tenho uma réplica da API e tá seguindo aqui a afinidade vou dar um confere lá kubectl get services pegar aqui esse cidadão

**[05:14]** esse cidadão, abrir aqui uma tela, tá, Swagger, minha aplicação não tá rodando, vem aqui, não get, tá aqui, listando de boa. Agora vou aumentar a quantidade de réplicas, vou ver aqui nesse cara e aqui tá alterando de boa cubi ctr get pod off wide e deixa eu abrir mais isso aqui para ver com mais detalhes deixa eu limpar para focar realmente nisso um par pra focar realmente nisso ó aqui ó, ele já começou a fazer uma distribuição diferente, ó eu tenho, cadê o MongoDB, tá aqui na AB34 ó, eu tenho até alguns aqui na AB34 mas não tenho até alguns aqui na AB34, mas não são todos.

**[06:28]** Aqui, AB34, A034. Mas ele está seguindo a anti-afinidade. Só que, como é preferencial, ele vai lá e distribui também em outros casos precisa ele não vai te seguir só risca mas por exemplo que eu botei muitos mas deixa eu diminuir aqui eu botei muitos aqui tem poucos nós se não me engano tem quatro nós vamos dar, deixa eu conferir aqui. Pub Ctr, GetNodes, tem quatro nós. É isso aí. Mas como é preferencial, ele vai fazer.

**[07:14]** Só que deixa eu colocar aqui, por exemplo, vou ter que diminuir aqui primeiro para ele redistribuir. Porque, voltando aqui, isso é durante o scheduling e ignorando a execução ou seja essa regra só conta no momento em que eu faço o agendamento depois ele ignora depois está rodando não faz diferença então eu tenho que me preocupar nisso no momento em que eu tô agendando que vai ser criado executar aqui novamente matar esse cara no caso que eu reapliquei deixa eu botar aqui no caso 1 tá certo agora eu aplico e aí novamente que que ele vai fazer vai ficar no mesmo nó se eu criar agora uma réplica, botar aqui uma réplica, esse cara botar dois, ele já vai para outro nó.

**[08:42]** eu tenho um rodando em outro nó. Aqui, o Mongo está em um nó, a API está no mesmo nó que ele, e agora tem esse que está em outro. Se eu aumentar para 4, ele vai colocar um em cada nó. Aqui, ó. A0, 34. D4, C4. AB, 34. CE, 8, 4, 4. 4CE844 aí mais que mais que 4 ele vai começar a ignorar a minha preferência aí ele vai ter que colocar em outros também aí o que que ele vai levar em consideração a regra de afinidade então provavelmente esse quinto nó esse quinto essa qu réplica, vai para o mesmo nó que o Mongo.

**[09:50]** Vamos ver. Aqui, olha que interessante. Eu tenho o Mongo. Eu tenho as minhas APIs. E como eu coloquei a quinta, eu tenho aqui duas réplicas no mesmo nó. Eu comecei a replicar e ele colocou a regra de afinidade em consideração. Já que a segunda regra, que é de ficar próximo, de ficar afastado, não posso seguir. Todos os nós já tem pelo menos uma réplica do pode, aí ele considera a outra preferência, que é ficar próximo do meu nó do MongoDB. Então, notem o poder que isso me dá na hora de montar o design de distribuição da minha aplicação no Cluster Kubernetes.

**[10:41]** E com isso, eu tenho ganhos em resiliência, performance, que eu posso colocar os pods no mesmo nó para garantir menos latência, posso garantir resiliência, posso fazer distribuição por região, posso, cara, controlar totalmente para onde o meu pod vai ser agendado.

---

← [Taint e Tolerations](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a07-taint-e-tolerations.md) · [Node MasterTaint](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a09-node-mastertaint.md) →
