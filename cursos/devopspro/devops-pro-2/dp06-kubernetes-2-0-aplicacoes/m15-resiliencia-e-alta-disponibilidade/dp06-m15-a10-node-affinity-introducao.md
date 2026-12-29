---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 10
titulo: "Node Affinity - Introdução"
duracao: "03:34"
status: transcrita
conteudo_id: 831
video_id: "e42a8d90-3185-49a1-9bd2-716ec4176fd5"
temas: []
---

# Node Affinity - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Node Selector - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a09-node-selector-pratica.md) · [Node Affinity - Prática parte 01](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a11-node-affinity-pratica-parte-01.md) →

## Transcrição

**[00:00]** Bom, então você aprendeu a primeira forma de criar um comportamento diferenciado no seu scheduler para endereçar as suas aplicações no Cluster Kubernetes, utilizando o Node Selector. Mas o Node Selector, a gente já viu que ele tem uma forma meio bruta de trabalhar, onde eu preciso especificar a label no meu Worker Node, eu preciso especificar o o selector no meu pod e caso não tenha essa label em lugar nenhum ele não vai ser agendado não vai ser executado ali no meu cluster kubernetes então essa forma ajuda bastante mas é uma forma muito simples e bruta de você trabalhar então agora a gente vai ver como trabalhar com o Node Affinity.

**[00:45]** O Node Affinity, ele também vai trabalhar baseado em labels. Na verdade, a gente já viu aí que no Kubernetes, os objetos, eles se interagem ali como labels, mas ele tem ali algumas vantagens. A primeira dela é você definir regras muito mais flexíveis. Você pode definir que essa regra, esse comportamento de ter essa label específica, ou ter as labels específicas que você vai determinar, elas podem ou não ser obrigatórias. Então, por exemplo, o caso que a gente viu em que eu tinha ali um pod que tinha que ser executado dentro do meu cluster, mas por conta da falta de recurso em nenhum worker node lá que tivesse aquela label, os meus podem ficar em pending.

**[01:33]** Eu posso colocar com o Node Affinity essa regra como opcional. E aí, caso eu não tenha uma máquina com disco SSD para ser executado para executar minha aplicação a minha aplicação vai ser executada em um outro worker-node com um HD normal por exemplo e aí é melhor você ter a sua aplicação sendo executada com mais uma réplica do que ela não está em execução tá entende é claro que também tem situações que isso tem que ser obrigatório como por exemplo ter de gpu habilitado naquele workernode principalmente para aplicações baseadas em machine learning né isso daí é um requisito básico e é obrigatório então você pode colocar com o node affinity algo como obrigatório ou não além disso você consegue colocar com o Node Affinity é peso nas configurações peso nos requisitos onde um requisito ele tem maior preferência em relação ao outro ele tem ali uma obrigatoriedade maior ele tem ali esse peso maior e aí o modo de escolher os worker nodes para executar sua aplicação também vai ser diferente.

**[02:51]** Você pode definir esse peso em relação aos requisitos. Além disso, você pode trabalhar com outros tipos de operadores além de seleção, onde não necessariamente eu vou ter ali uma label com um valor específico, eu posso simplesmente utilizar uma regra em que eu tenha essa label, ou que essa label tenha vários tipos diferentes de valores, eu posso colocar aí muito mais flexibilidade no Node Affinity. Então agora, vamos ver como trabalhar com o Node Affinity e trabalhar com essas regras diferentes do Node Selector.

---

← [Node Selector - Prática](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a09-node-selector-pratica.md) · [Node Affinity - Prática parte 01](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a11-node-affinity-pratica-parte-01.md) →
