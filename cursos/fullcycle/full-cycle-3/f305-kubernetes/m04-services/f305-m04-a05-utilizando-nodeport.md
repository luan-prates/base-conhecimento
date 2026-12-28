---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Services"
aula: 5
titulo: "Utilizando NodePort"
duracao: "06:52"
status: transcrita
conteudo_id: 6858
video_id: "c358dceb-4baf-4970-b8d0-d00916b6101e"
temas: []
---

# Utilizando NodePort

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Services](f305-m04-services.md)

← [Utilizando proxy para acessar API do Kubernetes](../m04-services/f305-m04-a04-utilizando-proxy-para-acessar-api-do-kubernetes.md) · [Trabalhando com LoadBalancer](../m04-services/f305-m04-a06-trabalhando-com-loadbalancer.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora nós vamos entrar num tipo diferente de serviço, tá? E esse serviço ele é chamado de NodePort, tá? Esse serviço, vamos dizer assim, ele é o mais arcaico que você pode ter quando você quer acessar o cluster Kubernetes de fora dele. Como a gente falou no vídeo atrás, a gente acabou falando sobre o cluster IP e esse cluster IP, ele acaba gerando um IP interno no seu cluster, que você consegue acessar esses serviços internamente. Porém, quando nós precisamos acessar de fora esse camarada, nós temos que ter outros tipos de serviço. Um tipo de serviço que facilita a sua vida pra você acessar o seu cluster de fora do Kubernetes é um camarada chamado de NodePort, tá? Como que escreve esse camarada aqui, ó, assim, ó.

**[00:57]** NodePort. Pra que que serve o NodePort? Funciona da seguinte forma, somente pra você entender. Vamos imaginar que eu tenho o Node 1, tá? A máquina 1, a máquina 2, a máquina 3, todas essas máquinas aqui estão rodando o Kubernetes, tá? Aqui tem um monte de pod, um monte de pod de cada máquina, tudo espalhado e tudo mais. Aí, de repente, eu quero acessar um serviço utilizando o NodePort. Então, o que que significa? Significa que, quando eu falar que eu quero usar um NodePort, eu vou associar uma porta alta nesse cara aqui, ó. Uma porta maior que 30 mil, tá? E menor, e tem que ser menor de 32, acho que é 767, é isso, 767, legal? Quando, vamos imaginar que eu falo que a porta é 30.001, legal? Quando eu faço isso e crio um NodePort, essa porta, ela vai ser aberta em todos os meus nodes, ok? E o que vai acontecer é, qualquer pessoa que souber o IP, o endereço de qualquer um dos nodes do seu cluster e acessar essa porta, vai cair naquele seu serviço. Basicamente é isso que o NodePort faz.

**[02:18]** Ele gera uma porta e libera essa porta em todos os seus nodes do cluster, assim, independente do node que você vai acessar, você consegue entrar naquele serviço. Normalmente, o que eu vejo o pessoal utilizando esse serviço é quando você quer fazer uma demonstração, fazer qualquer coisa aqui, ou quer fazer uma forma meio que temporária de exibir um serviço, que depois vai sair do ar, etc. Você trabalha utilizando o NodePort. Vamos dizer que a forma mais arcaica, tem gente que fala, se eu quero trabalhar com o meu próprio load balancer, ou qualquer coisa desse tipo, eu posso usar o NodePort, etc. De qualquer forma, na prática, estou dizendo a experiência que eu tenho, minha experiência, o Wesley. Vai ser muito raro você usar esse tipo de cara, NodePort, principalmente para colocar aplicações em produção, porque a gente tem, inclusive, serviços mais adequados em relação a isso, beleza? De qualquer forma, eu tenho que passar isso pra você, então vamos lá, NodePort entre a porta 30.000 e 32.767. Nesse range, você pode criar e alocar o NodePort.

**[03:30]** Como que eu faço aqui, Wesley? Coloco aqui o NodePort, 30.000, 0.0.1, posso fazer isso, ou se eu não passar nada aqui, ele vai gerar uma porta automaticamente pra mim. Então eu vou colocar esse cara aqui pra mim, vou tirar essa porta base aqui desse port, legal? E o que mais que eu vou fazer? Tem mais alguma coisa pra fazer em relação a isso? Acredito que não, acho que em relação ao NodePort, é a apenas isso aqui mesmo. Ah, eu posso colocar a minha porta 80 também aqui, caso eu queira trabalhar de outra forma, mas em tese eu não preciso colocar esse cara aqui. Vamos ver o que acontece aqui, galera? Na realidade, eu acho que tem que botar o porta 80, vamos lá. kubectl apply-f, k8s, service, coloquei aqui, ele vai falar, ele está falando que eu preciso da porta mesmo. Sabia que estava ali, vou colocar aqui naquele mesmo esquema, porta 80, mas como ele vai ser um NodePort, ele vai liberar esse cara aqui também. Então vamos lá, prontinho, configurado, vamos ver agora aqui o nosso NodePort, kubectl get-services e agora está aqui. Então o que acontece é o seguinte, vai acontecer o seguinte, todo mundo que acessar qualquer um dos Nodes do meu cluster pela porta 3001, vai

**[05:11]** cair na porta 80 do meu serviço e todo mundo que cair na porta 80 do meu serviço, vai ser redirecionado para a porta 8000 do container que está rodando esse serviço. É basicamente isso, pode parecer uma lambança, mas basicamente o que acontece é, esse meu cluster, eu acho que ele tem quatro nós, o master e o worker 1, 2 e 3. Se eu pegar o IP de qualquer um desses caras e acessar usando essa porta 30001, por exemplo, eu vou cair nesse meu serviço go-server-service. Então essa que é a ideia, eu consegui expor uma porta para fora aqui do meu cluster. Basicamente é essa a ideia, foi isso que a gente acabou fazendo. Então não tem muito segredo, qualquer Node que eu tiver acesso e acessar essa porta, eu vou conseguir entrar. Lembrando que é entre a porta 30000 até a porta 3767. Então isso é um ponto importante para falar, apesar que não é 30767, é 32767. Então é entre esse range que você pode trabalhar aqui. Então com isso você já consegue utilizar o famoso NodePort utilizando o Kubernetes. Maravilha? E depois desse vídeo aqui, a gente tem um outro tipo de serviço. Vamos lá!

---

← [Utilizando proxy para acessar API do Kubernetes](../m04-services/f305-m04-a04-utilizando-proxy-para-acessar-api-do-kubernetes.md) · [Trabalhando com LoadBalancer](../m04-services/f305-m04-a06-trabalhando-com-loadbalancer.md) →
