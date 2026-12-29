---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 5
titulo: "Labels selector - Introdução"
duracao: "04:48"
status: transcrita
conteudo_id: 642
video_id: "fdc4a134-2f5c-40b2-88d7-653e8413fbbf"
temas: []
---

# Labels selector - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [ReplicaSet - Introdução](../m03-primeiros-passos/dp06-m03-a04-replicaset-introducao.md) · [Labels selector - Prática](../m03-primeiros-passos/dp06-m03-a06-labels-selector-pratica.md) →

## Transcrição

**[00:00]** Mas antes da gente ir para a prática do RepCassette, eu quero explicar para você outro conceito que é muito importante no Kubernetes, que é o conceito de Labels e Selectors. O que acontece? Aqui você já vê que a todo momento no Kubernetes eu tenho ali um tipo de objeto interagindo com outro. Aqui no caso eu tenho o RepCassette interagindo com o Pod, mas eu tenho réplica 7 interagindo com o pod mas eu tenho também o cert que a gente vai ver depois tem diversas interações entre os objetos no kubernetes mas como é que eu faço para definir como o objeto vai interagir ou quais os objetos vão interagir entre si é aí que entra o conceito de labels e selectors. O que acontece aqui?

**[00:46]** Sempre que eu crio um objeto no Cluster Kubernetes, pode ser aqui no caso, eu vou botar aqui um pod. Vou botar dois pods aqui diferentes, certo? Vou começar aqui com um, depois a gente copia aqui para o outro. Mas sempre que eu crio um pod ou qualquer objeto no Cluster Kubernetes, eu posso inserir labels nesse objeto, o que seria uma label? Labels são um conjunto de chave e valor onde eu consigo colocar aqui uma chave, como por exemplo app, web, aqui no caso é uma chave eu tenho aqui um par de chave e valor, onde eu tenho aqui a chave vai ser o app, o valor vai ser o web. No caso, deixa eu diminuir aqui um pouquinho. Diminuir demais.

**[01:31]** Colocar aqui dessa forma. Então, eu posso colocar, por exemplo, aqui no caso, o app web. E eu posso colocar aqui outro chave valor que seja, sei lá, a versão aqui do meu pod. Vou botar aqui versão, sei lá, a versão aqui do meu pod. Botar aqui versão, sei lá, 1.0, certo? Botar aqui dessa forma, ó, 1.0. E aí, dessa forma, eu consigo botar vários elementos de chave valor aqui no meu objeto, aqui no caso, o pod. E cada objeto pode ter aqui labels com valores diferentes. diferentes posso criar aqui um outro pode na com leigos aqui diferente posso botar aqui o ep web também mas esse aqui vai ter a versão será 2.0 esse aqui já é diferente e aí quando definiro essas labels eu consigo também utilizar o objeto que vai interagir com outro selecionando ele a partir de selectors aí o que que vai acontecer o selector quando eu declaro um selector no meu objeto quer dizer que eu vou buscar outros objetos que seguem a condição que eu coloquei no selector, que vai ser o que?

**[02:46]** As chaves e valores ali da label. Então, eu posso colocar aqui, por exemplo, appWeb, que seria aqui uma label que eu vou buscar, certo? E poderia colocar aqui outra label que seria a versão da aplicação como por exemplo aqui, versão 2.0 aqui eu estou marcando um objeto quando eu uso label, aqui quando eu uso label eu estou marcando o objeto com valores e quando eu uso o selector, eu estou selecionando os objetos com esses valores, então quando eu uso o selector, eu estou selecionando os objetos com esses valores. Então, quando eu coloco aqui, eu vou botar aqui, por exemplo, o réplica 7.

**[03:32]** E aqui, no caso, é o selector. Então, quando eu coloco dessa forma aqui, eu estou interagindo com os pods que tem o web 2.0. E aí, ele vai estar aqui ó no caso do pod vai estar interagindo com esse pode aqui caso eu remova essa label aqui coloca só o app web ele iria interagir aqui com os dois objetos que está seguindo a seleção só do app web. Aqui no caso nem seria um RepCassette, mas é só um exemplo. Pode ser que um outro objeto. Mas eu quero que você entenda esse conceito de labels e selectors. Quando eu estou trabalhando com a label, eu estou marcando o objeto ali com alguns valores. Quando eu estou utilizando o selector, eu estou buscando os objetos que tem esses valores. Isso aqui é muito importante você entender, porque é um conceito que é muito utilizado no Kubernetes.

**[04:29]** Os objetos vão estar interagindo ali o tempo todo. Você vai ver com o replica set, você vai ver com o set e muitos outros objetos que a gente vai ver aqui na evolução do curso, certo? Então, antes da gente falar sobre o replica set na prática, eu quero mostrar para você um exemplo prático aqui do uso de labels e de selectors.

---

← [ReplicaSet - Introdução](../m03-primeiros-passos/dp06-m03-a04-replicaset-introducao.md) · [Labels selector - Prática](../m03-primeiros-passos/dp06-m03-a06-labels-selector-pratica.md) →
