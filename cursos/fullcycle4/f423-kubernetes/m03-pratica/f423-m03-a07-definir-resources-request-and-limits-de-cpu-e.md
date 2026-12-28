---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Prática"
aula: 7
titulo: "Definir resources (request and limits) de CPU e Memória"
duracao: "06:15"
status: transcrita
conteudo_id: 17818
video_id: "f9b69ff1-fa4d-40a1-86b6-4f9aea9bd7f6"
temas: []
---

# Definir resources (request and limits) de CPU e Memória

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Prática](f423-m03-pratica.md)

← [Definindo estratégia de RollingUpdate](../m03-pratica/f423-m03-a06-definindo-estrategia-de-rollingupdate.md) · [Instalar o service metrics no K8S](../m04-metrics-e-escala/f423-m04-a01-instalar-o-service-metrics-no-k8s.md) →

## Transcrição

**[00:00]** Algo muito importante que a gente tem que ter controle é o total de memória e CPU alocada para cada pod. Por quê? Hoje, como a gente não definiu quanto de memória e CPU eu preciso requisitar e quanto que eventualmente eu posso utilizar, ele define, o Kubernetes entende que nesse caso, que eu vou utilizar zero CPU. Então, logo, se eu tiver um cluster, por exemplo, que está utilizando a capacidade máxima de CPU dele, Então, por exemplo, ele tem 9 cores de CPU, e eu já estou utilizando 8 pontos ou alguma coisa de CPU. Então, se eu não definir esses limites aqui, ou seja, o quanto de recursos eu quero, o quanto de recursos eu preciso para esse meu pod, para cada pod, ele pode jogar esse pod para lá, e quando esse pod precisar desse recurso computacional, seja CPU ou memória, ele não vai funcionar, ele vai cair, vai dar uma sobrecarga, enfim, a gente vai ter vários problemas.

**[00:55]** Então, para resolver isso, o que a gente faz? Antes disso, só mostrar uma coisa aqui. Então, se dá um kubectl describe, describe, pod, e aqui eu passo o nome do pod. Ele mostra aqui todos os detalhes do pod, a imagem que está utilizando. Então, tem várias informações bem interessantes aqui. Está aqui nossos libraries, enfim, portas. Então, tem muitas informações interessantes. Mas eu quero mostrar isso aqui. Que é o class. Que é o best effort. Que é o valor default, que é quando a gente não definiu essas configurações, eu não defini os meus recursos, a quantidade de CPU e memória que eu preciso. Como que a gente resolve isso? Eu venho aqui nas configurações do nosso container, tem que tomar cuidado aqui para fazer sempre alinhadinho, aqui eu vou usar o nosso resources, request, eu vou falar que eu preciso de um total de 128 de memória, e eu vou precisar sempre de 250 de CPU, na verdade isso aqui é muita coisa, vou deixar aqui só com 50 de CPU.

**[02:00]** 128 é mais ou menos um padrão, lembrando que depende muito da aplicação, às vezes você toma uma aplicação legada, você vai precisar de mais memória, aplicação que às vezes é uma aplicação que precisa de menos, aí você vai validando. Vou deixar aqui apenas com 3 pods e vou aplicar esse cara. Então, kubectl apply, aplica o nosso deployment, ele vai matar todos aqueles pods que estão inutilizados, vai deixar apenas 3, tem apenas 3 aqui disponíveis. Está criando novos dois, quando estiver disponíveis, mata outros dois. Aí eu termino aqui. Faltou só mais um. Esse aqui ficando disponível vai matar o outro antigo. Lembrar que agora ele está limitando. Se eu tentar dar um kubectl top, deixa eu ver aqui, kubectl top, TopPods, ele me mostra o total de memória e CPU utilizados.

**[02:53]** As métricas não estão disponíveis aqui, depois a gente pode instalar um cliente para conseguir ter acesso às métricas, mas ele não está, ou seja, o ponto é que já está limitado. Então, isso aqui é algo muito importante. A gente já testa isso aqui. Então, aqui eu estou falando o quanto que eu estou requisitando. Além do requisitar, deixa eu só dar um describe aqui para ver de novo. Você vai ver que ele mudou a nossa config ali. Describe. Vou pegar aqui desse novo pod com a nova config. E você vai ver agora que o QoS dele é outro. Deixa a gente ver aqui. O nosso QoS class é o birthState. Então aqui a gente já tem um controle melhor, porque agora ele só vai alocar esses pods nos clusters, nos nodes que realmente tem espaço.

**[03:41]** Inclusive aqui, se você quiser ver, vamos para o pctl, get pods menos o white. Ele mostra inclusive qual o node que está aqui. Beleza? A visualização não ficou legal, mas você pode abrir aqui em cima. Aqui, mostra inclusive qual o cluster que ele está, ou seja, qual o nó que ele está. Então você já está num nó que tem esses recursos aqui. Além disso, eu posso colocar alguns limites, como por exemplo, um limite máximo que esse pod pode utilizar, às vezes você tem um processamento pesado que acontece em alguma parte específica do seu sistema. Então eu falo assim, olha, o limite máximo é 256 de memória e de CPU 500 MB. Aí ele consegue, o Kubernetes alocar, então se o Node tem esses recursos disponíveis onde eu posso reutilizar, no caso a memória aqui ele já pega o Node...

**[04:31]** já considerando o limite. O CPU não, porque normalmente você roda de forma ociosa em picos específicos, então ele consegue alocar mais de acordo com o requisitado. Mas o limite que eu posso chegar sem matar esse pod é esse daqui. Porque, por exemplo, se eu bato agora, por qualquer motivo, tem um endpoint meu ali, uma parte da minha aplicação, que ele vai lá e utiliza mais de 256 MB de memória, ele vai dar um OMG Killer, um MK Killer. Ou seja... Porque essa aplicação, por algum motivo, naquela parte específica, utilizou mais recurso que eu limitei. Então esses limites que são extremamente importantes até mesmo, para não estourar o meu cluster, não estourar o meu node. Porque eu penso o seguinte, se eu não defino o limite, e eu vou lá e utilizo mais recurso computacional do que eu preciso naquele momento de um pod específico, por conta de um bug no meu sistema, de uma implementação mal feita, ele vai consumir todo o recurso daquele node e pode prejudicar outros pods, pode prejudicar outras aplicações que não tem nada a ver, Por conta justamente de não ter essas limitações.

**[05:33]** Eu não ter definido esses valores aqui. Então deixa eu atualizar aqui. Vamos aplicar de novo. Ele vai recriar agora com os nossos limites. Aí para a gente ter certeza que está tudo funcionando. Então vem aqui e passa o nosso port forward de novo. Vou aguardar que os nossos portes estiverem ok. Pronto. E se eu acessar aqui, vai estar tudo ok. Está aqui tudo bonitinho. Beleza?

---

← [Definindo estratégia de RollingUpdate](../m03-pratica/f423-m03-a06-definindo-estrategia-de-rollingupdate.md) · [Instalar o service metrics no K8S](../m04-metrics-e-escala/f423-m04-a01-instalar-o-service-metrics-no-k8s.md) →
