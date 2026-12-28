---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Statefulsets e volumes persistentes"
aula: 4
titulo: "Criando StatefulSet"
duracao: "14:21"
status: transcrita
conteudo_id: 6880
video_id: "ca81f693-3b60-4940-ae61-5e9cff97e34e"
temas: []
---

# Criando StatefulSet

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Statefulsets e volumes persistentes](f305-m08-statefulsets-e-volumes-persistentes.md)

← [Entendendo Stateless vs Stateful](../m08-statefulsets-e-volumes-persistentes/f305-m08-a03-entendendo-stateless-vs-stateful.md) · [Criando headless service](../m08-statefulsets-e-volumes-persistentes/f305-m08-a05-criando-headless-service.md) →

## Transcrição

**[00:00]** Bom pessoal, seguinte, agora eu quero fazer uma brincadeira aqui com você em relação à parte do StatefulSet, legal? Seguinte, eu vou criar agora aqui um outro cara aqui chamado de StatefulSet, statefulset.yml Esse nosso StatefulSet a gente vai subir um MySQL bem simplesinho aqui pra gente brincar, mas pra isso eu quero mostrar, como eu falei pra você, aquele comportamento que eu acabei mostrando meio que na teoria no vídeo anterior. Então vou colocar aqui, API version, dois pontos, apps barra v1, maravilha, kind e aqui é StatefulSet, os dois S são maiúsculos, tá? Aqui eu vou colocar metadata, metadata, eu vou colocar um name aqui, eu vou chamar esse cara de MySQL, legal? Vou colocar aqui labels, app, dois pontos, MySQL, maravilha, vou colocar aqui a minha especificação, e na minha especificação eu vou colocar o template aqui do meu pod que eu quero subir, né?

**[01:20]** Então vamos lá, metadata pro meu template do meu pod, vai ser labels, aqui pra mim, aí eu vou colocar app, dois pontos, MySQL, na realidade eu acho que nem precisava o matlabels, depois a gente ajusta essa parada, não tem problema. E agora aqui basicamente é onde eu vou colocar a especificação do meu pod, tá? Onde eu vou colocar aqui containers, e o container que eu vou colocar aqui, adivinha o nome dele, MySQL, e também a imagem dele, eu vou colocar aqui a imagem do MySQL, show de bola? Vou colocar aqui nesse momento também aquele seletor, né? Pra matlabels, então eu vou colocar aqui, eu vou colocar aqui réplicas, vai, colocar aqui cinco réplicas, aqui pra mim, desse cara, selector, matlabels, app, dois pontos, MySQL, pra eu poder selecionar lá que nem no nosso service, tá? Então não mudamos nada até agora, basicamente, do que a gente fez até o momento, legal? Então pessoal, se eu mostrasse isso pra você, e isso aqui tivesse escrito deployment, você ia falar que é um deployment, tá?

**[02:57]** Basicamente era isso que você ia acabar falando aqui pra mim, tá? Porque no final das contas, é um deployment. Deixa eu até tirar essas labels aqui, e deixa eu jogar as minhas réplicas aqui em cima, pra ficar mais fácil pra eu olhar, aqui, deixa eu jogar o meu selector lá em cima, que nem eu sempre gosto também, aqui pra mim, tá? Então se você olhar isso aqui, é um deployment, tá? É um deployment, tudo que eu acabei de colocar aqui, é um deployment. Vamos subir esse deployment, eu vou mudar aqui pra três réplicas somente, pra gente não perder muito tempo, tá?

**[03:45]** Vou sair daqui, vou dar um kubectl apply-f k8s statefulset, pedir pra ele criar, kubectl get pods, e ele tá criando aqui os meus templates, agora aqui ó, meus três MySQLs aqui, tá? Container creating aqui, vai demorar um pouquinho, vamos aguardar, ele deve tá tendo que baixar a imagem, né? Vamos aguardar um minutinho. Oxe, por que que não tá criando o meu template, meu amigo?

**[04:37]** kubectl logs esse cara aqui, ele tá waiting for the container creating. Cara, isso aconteceu comigo esse disk aqui, que era mesmo? Vou aguardar mais um minutinho aqui. Oxe, ele não conseguiu pegar. Ah, eu não passei as variáveis de ambiente, né? Vamos lá Wesley, senão aí não tem jeito, né? Aí não tem jeito, se você não colabora também Wesley, aí também não tem jeito, vamos passar as nossas variáveis de ambiente, então vamos lá.

**[05:36]** Minha variável de ambiente é, vou aqui, name, primeira variável de ambiente é MySQL, root, password, value, eu vou colocar root, aí eu tenho uma outra variável de ambiente também, eu acho que é só root e password que eu precisava. Vamos rodar de novo? Vamos, apply, kubectl getpo, vamos lá.

**[06:31]** Criou um container, tá criando outro, tá terminando um, tá terminando outro, e eu tenho os meus containers rodando aqui com o MySQL. Show de bola? Então tá aqui, galera, os meus três containers rodando o meu MySQL. Agora, o grande ponto de tudo isso, no final das contas aqui, galera, é o seguinte, qual desses seria o master? Obviamente que eu não vou fazer a configuração de réplica, nada disso, mas vamos partir do princípio que esse fosse o master, e daí de repente eu quero escalar esse cara, eu quero mudar as réplicas, eu quero tirar réplicas. Eu não consigo garantir essa ordem, entende qual é o problema? Eu não consigo garantir essa ordem, isso aí vai nos atrapalhar pra caramba, ok? Então, por conta disso, eu posso fazer o seguinte, kubectl delete deploy MySQL, vou matar aqui, ele vai terminar meus pods, e tá terminando. E agora, eu vou mudar esse cara aqui, então, pra StatefulSet.

**[07:58]** Olha só o que vai acontecer aqui nesse nosso caso. O StatefulSet, ele pede pra colocar alguma coisinha aqui diferente no Spec, né? Ele tem dois Specs, se eu não me engano. Hum, tem mais uma coisa no StatefulSet, deixa eu ver se eu consigo rodar com ele desse jeito, se não der, eu vou ter que colocar uma outra paradinha aqui pra vocês, que a gente já vai falar. Beleza, não vai ter jeito, eu vou ter que colocar aqui. Seguinte, pessoal, todas as vezes que você vai subir um StatefulSet, você vai precisar também colocar algo chamado de ServiceName. Quando você for trabalhar com StatefulSet, você vai trabalhar com algo que a gente chama de HeadlessService. Não vou falar disso agora, segura onda, porque a gente já vai falar sobre isso, tá? Segura onda um pouquinho.

**[09:02]** Então, eu vou chamar esse serviço meu aqui de MySQLH, porque ele vai ser Headless, tá? Esse vai ser o nome do meu ServiceName. Então, agora eu vou botar esse cara pra rodar, criei o meu StatefulSet, vou dar um GetPod, olha só que interessante, ele criou o MySQL-0, tá rodando, tá criando o MySQL1 e criou o MySQL2. Perceba, galera, que a partir de agora ele já tem uma ordem para criar essa parada. E se eu quiser escalar esse nosso processo, a coisa fica diferente, porque se eu mudar agora aqui, sei lá, para 8 réplicas, deixa eu atualizar isso aqui agora, olha o que vai acontecer. Ele vai criar 3, depois da 3 ser criada, ele cria 5, perceba que ele vai criando um de cada vez, em uma determinada ordem, ele garante essa ordem de criação aqui pra gente, tá? Então, isso aí é um dos pontos super importante, porque a gente precisa ter essa noção de quando nós estamos trabalhando com o StatefulSet. O mais louco é que se eu falar que eu quero 3, ele não vai deletar aleatoriamente, ele vai deletar na ordem de trás pra frente, vai matar 7, depois vai matar 6, matar 5, e assim vai. Por quê? Porque ele precisa dessa ordem sendo trabalhada, legal? E o mais interessante de tudo isso é

**[10:45]** que, como esses caras, eles são Statefuls, eles têm a ordem de criação, a ordem de saída, tá? Você vai ter que definir um DNS name pra ele, que nesse nosso caso a gente chamou de MySQLH, você vai entender o porquê, a gente vai falar sobre Headless Service e por que esse cara vai nos ajudar durante todo esse nosso processo. Então, por hora, o que eu queria te mostrar é essa facilidade e essa ordem de criação que ele acaba fazendo aqui para nos ajudar. Ah Wesley, mas eu sou diferente. No StatefulSet que eu tenho aqui, nesse meu problema, eu não preciso que essa ordem de criação, seja criar um, depois criar outro, depois criar outro. Pode criar em forma paralela. Como é que você faz? Aí eu posso colocar um PodManagementPolicy e aqui eu posso colocar paralelo. E aí o que acontece se eu colocar aqui, sei lá, oito novamente?

**[12:02]** Opa! Ah, eu vou ter que escalar na mão pra fazer nesse caso, tá? Não vai ter jeito. Eu vou, posso, acho que eu posso colocar réplicas assim. Ele não vai deixar subir dessa forma. Mas, basicamente, o que acontece é o seguinte, eu tenho o ServiceName, eu tenho o PodManagementPolicy, aqui, kubectl delete StatefulSet myCQL.

**[12:51]** Pronto, agora ele deixa eu criar no formato paralelo, kubectl get pod, ele vai ter só um, e agora eu posso escalar esse cara, por exemplo. Ah Wesley, é só mudando as réplicas desse jeito que dá pra escalar? Não, eu posso escalar até assim, kubectl, por exemplo, scale StatefulSet myCQL, menos, menos, réplicas, igual a 5. E olha só, ele começa a criar todos em paralelo agora, ele não fica esperando criar um, depois criar outro, depois criar outro, eu posso fazer com que ele scale todos em paralelo, caso eu precise, tá? Então, isso você pode controlar também esse tipo de comportamento, apesar de que, na maioria das vezes, você vai preferir criar um, depois outro, depois outro, depois outro, ok?

**[13:55]** Então, esse era o primeiro ponto que eu queria mostrar, comprovando que eu acabei de falar no slide anterior, agora eu quis mostrar isso pra você. Agora, a gente vai começar a falar de HeadlessServer, e pra que serve esses benditos de HeadlessServer, serve-se, na realidade, vamos lá!

---

← [Entendendo Stateless vs Stateful](../m08-statefulsets-e-volumes-persistentes/f305-m08-a03-entendendo-stateless-vs-stateful.md) · [Criando headless service](../m08-statefulsets-e-volumes-persistentes/f305-m08-a05-criando-headless-service.md) →
