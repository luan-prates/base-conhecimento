---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Metrics e escala"
aula: 2
titulo: "Criando HPA"
duracao: "07:43"
status: transcrita
conteudo_id: 17820
video_id: "17887948-a448-4826-b0c1-36687a1dedd4"
temas: []
---

# Criando HPA

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Metrics e escala](f423-m04-metrics-e-escala.md)

← [Instalar o service metrics no K8S](../m04-metrics-e-escala/f423-m04-a01-instalar-o-service-metrics-no-k8s.md) · [Teste de stress nos pods](../m04-metrics-e-escala/f423-m04-a03-teste-de-stress-nos-pods.md) →

## Transcrição

**[00:00]** Agora a gente vai trabalhar com o nosso HPA, que é o Horizontal Pod Auto Scaling. O que é isso na prática? Atualmente, a gente tem a definição de três pods. Então, todo o meu tráfego vai se direcionando para esses pods e eles hoje têm limites, que é bem importante a gente entender sobre isso, sobre os recursos lá, tanto limite quanto recursos pré-alocados e limite tanto de CPU quanto de memória. Mas se eu mandar muito tráfego para esses pods e a utilização de recurso computacional neles crescer, eles podem não dar conta do tráfego. E com isso a gente pode ter uma queda. Existe um recurso chamado também que eu consigo, por exemplo, alocar mais memória CPU por pod, só que não é tão interessante, não é legal, não dá tanta flexibilidade e pode sim trazer problemas.

**[00:53]** Mas a forma mais ideal mesmo é utilizando HPA que você vai ouvir falar muito. Horizontal Pod Autoscaler, ou seja, conforme nossos pods forem utilizando mais CPU ou memória, e ou memória, eu vou colocando mais, então por exemplo, nossos pods ali hoje temos aqui nosso pod da cor aqui, então nós temos aqui nosso pod que ele tem os nossos CPU, se não me engano, 50 Mega, e memória, e 128 Mega, beleza? O que a gente pode fazer? Eu posso criar um HPA. Crio aqui um HPA. E eu ligo esse HPA.

**[01:42]** Vou ligar esse HPA. E vou ficar escutando os meus pods. De forma que eu vou falar assim: quando, por exemplo, esses pods atingirem, por exemplo, 50%. Vou colocar um limite maior. 60% do limite aqui de, por exemplo, CPU. De CPU. Ele vai criar novos pods. E eu posso aplicar isso tanto para CPU quanto... para memória. Então, eu defini aqui os limites, certo? Deixa eu aumentar aqui. E se esses pods aqui começarem a utilizar mais CPU e memória do que os limites do HPA, ele vai criar novos pods. E conforme a utilização também de memória e CPU vai abaixando, ou seja, aquele pico de acesso, aquele pico de processamento foi abaixando, ele também vai matando os pods.

**[02:37]** Então ele vai criando e removendo recursos computacionais de acordo com o que eu preciso. Então, eu vou deixar uma quantidade mínima, ou seja, a quantidade desejada que eu quero, quantidade mínima de réplicas, e eu vou definir também a quantidade máxima de réplicas que vai ter. Então, na prática, como isso funciona? Eu vou vir aqui, vou criar um novo arquivo, vou indicar o iOS, chamado hpa.emo, lembrando que o nome do arquivo tanto faz. Mas é interessante a gente seguir essa lógica aqui. Começo com o nosso API version. Aqui o tipo é Auto Scaling V2. O tipo, o kind, Horizontal Pod Autoscaler. Perfeito. Metadata. Aqui eu defino o nome desse cara. Normalmente eu gosto de colocar esse fixer HPA. Então, HPA V2 HPA.

**[03:26]** E aqui a gente passa as especificações. Então, primeiramente, o nosso target. O API version. Vamos passar o target desse cara aqui. O tipo, a gente pega o nosso deployment, que é esse deployment aqui. E o nome dele. Está aqui o nome. O nome dele é... HPA deployment, então aqui eu coloco o nome. Beleza? Agora aqui, a gente passa cuidado com essas orientações, que têm muitas pegadinhas. Eu vou falar que eu quero ter no mínimo 3 pods e no máximo, por exemplo, deixa eu colocar aqui, no máximo 10. Aí eu vou passar aqui as nossas métricas, que é a nossa unidade de medida. Então eu estou pegando aqui o resource, que é justamente o ponto importante. Isso aqui só funciona porque a gente já fez esse resource aqui, defendendo o nosso request e o nosso memory limit. Tanto para CPU quanto para memória.

**[04:14]** Então aqui eu passo o nosso resource, estou pegando o CPU, então o nosso CPU, estou monitorando o CPU, definindo a utilização, lembrando também que isso não funciona porque também a gente já instalou o Magic Server, se não instalar não funciona. Então quando a utilização estiver acima, ou seja, acima de 50%, ele vai colocar novos pods para atender essas métricas aqui, limitando ao máximo de 10 pods. Essa limitação também é importante porque... Às vezes no teu cluster você fala que esse cluster aqui é auto escalável. Então ele vai colocando mais nodes ali. E dependendo disso aqui fica muito caro a conta. Então a gente está falando de cloud. Cloud normalmente é caro. Beleza? Então vou deixar essas limitações dessa forma aqui. Deixa eu dar um cabelinho para ficar separadinho.

**[05:00]** Eu posso também pegar aqui e limitar também a memória. Então a mesma coisa. Então quando a memória passar de 50%. Ele vai ativar nosso target. Logo, com isso também, ele vai criar mais pods de acordo com a utilização de memória ou CPU. Se eu quiser falar de memória, eu vou dar uma esticada. Pode ir até 80%. Lembrando que a memória, você bateu o limite dele ali, ele dá aquele OOM Killer. Então vamos aplicar a nossa HPA. Vou colocar o caminho relativo. Vou vir aqui. kubectl apply -f. Se tiver algum erro aqui, ele vai falar pra mim. Criou. Se eu fizer um kubectl get HPA, tem aqui nossa HPA, ele ainda não conseguiu pegar aqui nossas métricas, mas se atualiza aqui e ele já pega, então se eu rodar aqui de novo, tá aqui ó, nosso target é 50%.

**[05:59]** Tá utilizando apenas 3, e no caso de memória, 16% eu tô utilizando, e o nosso target é 80%. E se a gente olhar aqui, Se eu posso rodar aqui o nosso comando também, cputctl top pods, a gente consegue ver nossos recursos que estão sendo utilizados, CPU e memória. E se eventualmente um pod, aqui ou outro, ele começa a utilizar mais CPU, memória e atinge qualquer um dos nossos targets aqui, ele vai colocar mais recursos. Então perceba aqui, deixa eu botar aqui de novo o nosso HPA, ele tem todas as informações, tá aqui o nome do nosso HPA, o que ele tá pegando, nossa referência, nosso deployment, que é esse deployment aqui, tá aqui os targets, a quantidade mínima, a quantidade máxima e as réplicas atuais. Então se eu tivesse 30 réplicas aqui, ele ia mostrar que tinha 30 réplicas.

**[06:46]** E aqui ele vai ter no máximo 10. 10 pods. Então, se eu tiver recebendo mais pods do que precisa, ou seja, se eu tiver recebendo mais requisições do que a limitação de pods que eu tenho, o nosso cluster vai cair. Então, tem que ter essas considerações. O mínimo aqui, o ideal, sempre é 3. Você tem um mínimo de pods 3. Então, é uma quantidade interessante. E a quantidade máxima depende muito. Depende de quanto você quer gastar para manter seu sistema disponível. Sempre a ver. E aqui, réplicas é o total atual. Beleza? Então na próxima aula a gente pode fazer um teste de carga utilizando o K6 ou utilizando alguma outra ferramenta, só para estressar nossos pods aqui. Então com isso a gente consegue verificar, ver nosso HPA aumentando a quantidade de réplicas aqui. Ele aumenta e abaixa também, de acordo com esses números aqui.

**[07:33]** Como está bem abaixo, ele vai manter quantidade mínima. Se estivesse acima, ele vai manter aqui o máximo. Pode chegar a 10, pode chegar a 7, aí depende muito.

---

← [Instalar o service metrics no K8S](../m04-metrics-e-escala/f423-m04-a01-instalar-o-service-metrics-no-k8s.md) · [Teste de stress nos pods](../m04-metrics-e-escala/f423-m04-a03-teste-de-stress-nos-pods.md) →
