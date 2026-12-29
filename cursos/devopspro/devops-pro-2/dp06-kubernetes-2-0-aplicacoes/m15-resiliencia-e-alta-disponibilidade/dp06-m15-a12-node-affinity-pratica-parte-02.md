---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 12
titulo: "Node Affinity - Prática parte 02"
duracao: "06:48"
status: transcrita
conteudo_id: 833
video_id: "2194f8d8-5696-4daf-b9c8-7ed1d0177f25"
temas: []
---

# Node Affinity - Prática parte 02

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Node Affinity - Prática parte 01](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a11-node-affinity-pratica-parte-01.md) · [Pod Affinity e Anti Affinity - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a13-pod-affinity-e-anti-affinity-introducao.md) →

## Conteúdo

Tabela de operadores

https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/#operators

## Transcrição

**[00:00]** Show de bola. Então agora vamos fazer o seguinte. Vamos colocar algo aqui diferente. Vamos trabalhar aqui com outros requisitos no Node Affinity. Agora eu vou alterar aqui esse Node Affinity para ele trabalhar com um preferencial. Com requisito preferencial. Mas eu vou botar alguns requisitos. Vou botar na verdade dois. E vou botar um peso aqui neles. Para a gente ver como é que vai ser a distribuição desse cara. Então eu vou alterar aqui, ao invés de 12, colocar 1 e aí depois eu escalo pra gente ver conforme ele vai escalando, como é que ele vai arrumando, né, aqui a distribuição. E aqui no Affinity, além do Preferred que eu já tenho aqui, que eu vou alterar, eu vou colocar ele aqui para seguir o princípio de que eu preciso preferencialmente utilizar o GPU Process, certo?

**[00:56]** Então eu vou botar aqui GPU Process igual a verdadeiro, certo? Tem que botar aqui entre aspas, certo? E esse cara vai ter o peso 1 Mas eu vou criar aqui mais um E vou colocar aqui o peso 2 Vou botar aqui um peso 2 nesse cara E eu vou botar baseado em região Vou botar aqui região Vou botar aqui região B Certo? E agora você vê que primeiro ele vai dar preferência a região e depois ao GPU process a Fabrício mas não deveria ter o gpu process como obrigatório sim mas aqui eu só tô trabalhando com as leis para gente entender a distribuição na porque como agora ele não tá trabalhando com o recorde ele tá trabalhando só com preferencial, com preferred, ele vai distribuir, dando preferência a esses requisitos, mas caso não tenha, ele vai colocar em qualquer um.

**[01:57]** É importante você definir o peso quando você tem requisitos mais importantes. E esse peso vai de 1 a 100 Então, cara, se esse requisito aqui for muito importante Você vai colocar o 100 Ah, Fabrício, mas putz, eu só tenho dois requisitos pra colocar peso 100? Sim, porque por debaixo dos panos O scheduler, ele tem outros requisitos também Então quando você coloca aqui o 100 Cara, você tá falando, olha, isso aqui é importante para a cara você entendeu né ele é muito importante aqui é você vai seguir esse cara você vai botar maior preferência nesse cara aqui então vamos lá eu vou pegar aqui e vou executar agora o kubectl apply-f deployment eu peguei aqui eu cortei aqui o vídeo e montei uma tabelinha tá com todos os todos os labels que eu coloquei em cada worker Node aqui do meu cluster para ficar mais fácil da gente visualizar então como eu botei aqui a preferência né aqui no do sem o peso sem aqui a região B e ele vai ter aqui também o gpu-process-tru vamos ver aqui na ele qual que eu tenho aqui que a região B e é verdadeiro aqui eu tenho região B e é falso a região B e é falso, então aqui o único verdadeiro é o 0,2 então como eu estou rodando aqui uma só, uma réplica só ele vai rodar ele provavelmente vai agendar lá no 2 então se eu vir aqui, cubctl get pod

**[03:37]** menos o wide ele tem que colocar ali no 2 se a gente executar, olha lá está no 2, então a gente consegue ter essa previsibilidade a gente consegue entender onde ele vai esquedular os meus pods então, se eu executar agora, pra ele aumentar a escala aqui do meu pod, qual vai ser o segundo nó, qual vai ser o segundo worker node que ele vai agendar na eu coloquei aqui a preferência da região b e ele vai levar em consideração então o 5 na 15 o 3 o 5 eo 3 ele vai colocar aqui no 2, no 5 e no 3.

**[04:26]** Então, deixa eu aumentar aqui a escala. Eu vou botar o em 5 aqui, que eu acho que já vai ser o suficiente. Então, deixa eu executar aqui. Novamente. Ah, beleza. Vamos botar aqui o "-o", o wide. Aqui, ó. Ele vai estar no... Deixa eu rodar aqui de novo, aqui, ele está no 2, no 5 e no 3. Então, percebe que eu consigo criar as políticas para definir exatamente aonde eu quero que esses pods sejam agendados. E aí, novamente, o que você vai levar em consideração? Recursos de hardware, como GPU, como uso de disco, região que você queira executar. Vamos dizer que você quer dar preferência a uma região mais próxima do seu cliente.

**[05:16]** Você pode utilizar aqui o Node Affinity para isso, seguindo sempre a combinação do Required e do Preferred. E levando em consideração sempre também aqui o peso se eu pegar aqui agora e verificar aqui com 10 que que vai acontecer em algum momento essas máquinas que têm preferência na hora de executar minha aplicação não vão ter espaço não tem recurso computacional suficiente para executar e a minha aplicação e aí o que que eu vou fazer eu vou colocar o melhor o kubernetes vai fazer ele vai executar em qualquer outro o que é no então eu viro aqui agora ó dá uma pai né e vai tá aqui se eu der um get pod menos o wide aí ele começa a colocar em outros nós começou a botar no 0 no 4 porque as máquinas que têm preferência já não tem mais nenhum recurso computacional lembrando eu vou colocar aqui essa tabela aqui de operadores para você poder seguir aqui verificar pegar aqui ó eu vou colocar aqui a tabela de operadores para vocês poderem testar e diversas outras combinações mas é importante que vocês testem aqui a afinidade porque você vê que é um conceito muito importante quando a gente fala em distribuição de das nossas aplicações no nosso ambiente

---

← [Node Affinity - Prática parte 01](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a11-node-affinity-pratica-parte-01.md) · [Pod Affinity e Anti Affinity - Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a13-pod-affinity-e-anti-affinity-introducao.md) →
