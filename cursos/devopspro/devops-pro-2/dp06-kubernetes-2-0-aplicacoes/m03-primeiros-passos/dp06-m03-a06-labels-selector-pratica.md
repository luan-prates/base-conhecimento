---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 6
titulo: "Labels selector - Prática"
duracao: "03:29"
status: transcrita
conteudo_id: 643
video_id: "32d916f5-be6f-4247-a2e4-60d7ba664510"
temas: []
---

# Labels selector - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [Labels selector - Introdução](../m03-primeiros-passos/dp06-m03-a05-labels-selector-introducao.md) · [ReplicaSet - Prática](../m03-primeiros-passos/dp06-m03-a07-replicaset-pratica.md) →

## Transcrição

**[00:00]** De volta aqui no VS Code, eu agora vou fazer o seguinte aqui. Eu vou trabalhar com esse pod aqui, só que agora eu vou alterar esse cara. Aqui no metadata, eu vou adicionar aqui as minhas labels. E aí eu vou botar aqui, no caso, a mesma coisa. App, Web, certo? E aqui eu vou botar a versão. No caso, eu não vou botar aqui 1.0, eu vou botar no caso aqui a versão como se fosse a versão Blue, certo? E agora eu vou fazer o seguinte, eu vou criar aqui um outro pod, né? E aí eu posso fazer isso aqui, né? Eu posso criar vários manifestos no mesmo arquivo. Só é importante aqui, ó, eu utilizar três traços pra separar, que aí eu coloco aqui, eu tô dizendo, olha, eu vou criar outro manifesto aqui, é, em seguida, aqui eu já terminei, aqui agora vai ser outro. E aí, aqui no caso, eu vou botar meu pod dois, tá? Aqui eu vou botar meu pod um e ali meu pod. E aqui na label, ao invés de utilizar o blue, eu vou utilizar aqui o green.

**[01:09]** E aqui eu vou botar a mesma coisa. Eu vou botar aqui, a imagem vai ser a green, que é uma nova versão, uma outra versão. Estou rodando dois pods diferentes, com versões diferentes aqui da aplicação. É a mesma aplicação com versões diferentes certo então agora que que eu vou fazer eu venho aqui no meu terminal e eu vou executar aqui ó clube ctr apply menos f e aí eu vou botar aqui o pode. Emo executo a lá e vai criar aqui os dois podes. Se eu executar aqui, ó, kubectl get pods ou get po, ele vai pegar aqui os dois pods. Mas agora eu vou utilizar esse conceito de labels e selectors. Eu vou adicionar aqui no meu kubectl get pods uma seleção baseada em label então eu vou colocar aqui a versão ou melhor botar aqui o app igual a web e aí eu coloco aqui ó ele vai pegar os dois porque os dois têm o app web né então não muda muita coisa mas se eu vir aqui agora e botar o versão e botar aqui é Blue opa botar aqui o Blue olha lá ele só retorna o primeiro porque só o primeiro tem a label Blue e aí se eu colocar aqui o Green a mesma coisa acontece ela só vai retornar o 2 porque é o 2 que tem a versão green.

**[02:45]** Então é assim que funciona esse conceito de labels onde eu coloco ali dados informações dentro do meu pod, eu marco ali o meu pod com informações ou qualquer outro objeto e depois eu seleciono aqui utilizando a seleção para ir buscar essas marcações em cada objeto. Agora para a gente continuar e falar sobre o replica set antes vamos fazer o seguinte vamos deletar aqui com o cubo CTL delete menos F certo e aí eu uso aqui o pod.yml ele vai deletar os dois objetos certo então agora que você entendeu e viu como funciona labels e selectors vamos lá entender na prática como funciona o replica set

---

← [Labels selector - Introdução](../m03-primeiros-passos/dp06-m03-a05-labels-selector-introducao.md) · [ReplicaSet - Prática](../m03-primeiros-passos/dp06-m03-a07-replicaset-pratica.md) →
