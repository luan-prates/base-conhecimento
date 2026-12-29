---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Os elementos básicos de um deploy no Kubernetes"
aula: 3
titulo: "Labels e Selectors"
duracao: "04:53"
status: transcrita
conteudo_id: 100
video_id: "5779fce2-a548-49bd-8d19-ba04bbede6b6"
temas: []
---

# Labels e Selectors

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Os elementos básicos de um deploy no Kubernetes](dp15-m07-os-elementos-basicos-de-um-deploy-no.md)

← [Pod](../m07-os-elementos-basicos-de-um-deploy-no/dp15-m07-a02-pod.md) · [ReplicaSet](../m07-os-elementos-basicos-de-um-deploy-no/dp15-m07-a04-replicaset.md) →

## Transcrição

**[00:00]** Outro recurso muito utilizado no Kubernetes são os labels e selectors. O label nada mais é do que elementos-chave-valor armazenados nos seus objetos no Kubernetes. Eles ficam junto com o metadata. Lá dentro do metadata você coloca labels e o elemento-chave e o valor dele. É muito utilizado para a organização dos objetos. Você coloca lá o tipo de aplicação, quem é que fez, a versão da sua aplicação. Você pode colocar qualquer coisa que vá organizar os seus objetos. E junto com isso, você também tem os selectors, que é uma forma de você selecionar certos objetos baseado nos labels que você colocou dentro dele.

**[00:46]** Como eu falei antes, isso é amplamente utilizado no Kubernetes. Você utiliza isso para réplica set, para selecionar os pods, você utiliza nos services para ele saber quais os serviços vão ser expostos por ele. Enfim, você vai usar ele em várias partes do Kubernetes. Vamos dar uma olhada na prática agora, como é que funciona isso antes da gente começar a mexer com o RepCassette. Para a gente ver sobre o label, eu vou me basear aqui no pod que eu criei anteriormente. Eu só vou mudar aqui um pouquinho, no caso aqui eu vou ter que ter dois. Vou colocar aqui, meu pode azul mudar aqui também pode azul aqui vai ser o mesmo ok e o app enginex opa as vezes o autocomplete não ajuda vou botar aqui versão azul então eu marquei aqui esse objeto com essas duas labels app enginex versão azul vou executar esse caso daqui a pouquinho mas antes eu vou criar uma cópia e vou botar aqui ao invés de azul colocar aqui verde e aqui eu vou mudar também pra verde onde está aqui blue vou botar green vou executar esses dois bluectl apply f vou botar aqui o diretório que eu vou executar os dois mas eu poderia por exemplo colocar meu pod azul e colocar aqui passando o outro também direto

**[02:48]** meu azul e verde poderia fazer dessa forma também criou vou listar aqui dois rodando uma olhada no desfaz do azul pode dar pra ver que as leigos no green e uma coisa que a mesma coisa o epi de nexx eles têm em comum versão é que muda eu quiser selecionar eles individualmente posso usar a seleção o bctl get pods versão igual a verde olha lá ele vai e pega só o que é verde que está marcado lá com a versão verde se eu tivesse outros, ele também iria me mostrar os outros que tem a versão verde e aqui a mesma coisa também se for azul ele mostra o outro se eu colocar aqui o app em index ele vai me mostrar os dois.

**[04:12]** Inclusive, essa seleção eu consigo utilizar até na hora de excluir. Cube CTR delete pod onde eu tiver a label igual a versão igual a azul, eleitor. Se eu fizer um get pod agora azul não tem mais. Então é assim que funciona o uso de labels e seleções. Aqui no caso eu utilizei as seleções com linha de comando, mas quando for utilizar com replica 7 ou services, vai ser na base de selectors. Que a gente vai ver agora no próximo vídeo.

---

← [Pod](../m07-os-elementos-basicos-de-um-deploy-no/dp15-m07-a02-pod.md) · [ReplicaSet](../m07-os-elementos-basicos-de-um-deploy-no/dp15-m07-a04-replicaset.md) →
