---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Namespaces"
aula: 1
titulo: "Namespaces no K8S"
duracao: "03:25"
status: transcrita
conteudo_id: 17830
video_id: "b2a0191c-6d08-4f12-a8d7-17a6455620e1"
temas: []
---

# Namespaces no K8S

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Namespaces](f423-m07-namespaces.md)

← [Usando PVC na prática](../m06-volumes-e-persistencia/f423-m06-a04-usando-pvc-na-pratica.md) · [Criando e Removendo namespaces](../m07-namespaces/f423-m07-a02-criando-e-removendo-namespaces.md) →

## Transcrição

**[00:00]** Agora eu vou falar um ponto bem importante no mundo de Kubernetes, que é justamente sobre namespace e como que a gente pode utilizar ele para separar nossas aplicações. Isso dá mais segurança, mais controle, é mais fácil você remover vários recursos de uma vez, é mais fácil também fazer testes. Então na prática como isso funciona? Então a gente tem aqui o nosso cluster, vou representar ele dessa forma aqui. Então a gente tem aqui o nosso cluster, dentro dele tem nossos nodes e etc. Isso aqui a gente já sabe muito bem. Beleza, então toda vez que eu crio, por exemplo, um deployment com os pods, então imagina que eu criei aqui um novo deployment, e ele tem seus pods aqui, então o nosso deployment, e aqui dentro tem os nossos pods, aqui o pod 1, pod 2, tem aqui todos os nossos pods aqui, beleza, então aí estaria cheio de pods aqui, e tudo ok.

**[00:58]** Como a gente não especificou namespace, então por padrão, tudo vai para default, então todos vão para esse mesmo namespace. Porém, a gente pode ter uma estratégia onde eu separo meus recursos por namespace, o que fica mais fácil. Por exemplo, eu quero fazer um teste agora, utilizando esse mesmo cluster aqui que está ocioso, ou seja, eu tenho as máquinas aqui, meus nodes, e está sobrando recurso, seja CPU, memória, etc. Então eu quero fazer um teste aqui. Então eu posso criar um namespace, por exemplo, de teste e fazer os testes aqui nele. Uma estratégia bem comum que tem também, embora eu particularmente adote uma estratégia diferente, Tem muitas empresas que utilizam o mesmo cluster, tanto para o ambiente de homologação de sandbox e para o ambiente de produção. Particularmente, eu gosto de separar, mas vai de cada caso. Tem empresas que adotam a estratégia e está tudo certo.

**[01:47]** Então, o que eles fazem? O que é comum fazer nesse caso? Você simplesmente separa por namespace. Então, tem um namespace de produção, um namespace de homologação, um namespace de sandbox e por aí vai. O que eu acho mais interessante e o que normalmente é mais amplamente utilizado no mercado? E a estratégia que eu gosto e utilizo. Em vez de você ter um cluster só, você teria dois, um para o teu ambiente de produção, mas as suas aplicações dentro deste cluster, elas ficariam, por exemplo, em namespace separados. Então você tem a tua aplicação principal, o teu core. Então você teria um namespace representando essa aplicação. Aí você tem outra aplicação que seria, por exemplo, uma API. Então você tem um outro namespace para representar essa API, um conjunto de APIs. Aí vai de estratégia.

**[02:39]** Então você pode criar um namespace diferente dentro deste mesmo cluster aqui para separar suas aplicações. O ponto é, não existe entre aspas certo e errado. O ponto é o que você quer. Então essa estratégia que eu recomendo, que é mais amplamente utilizada pelo mercado, é o que te dá mais segurança. Então você tem um cluster para produção, por exemplo, e você segmenta as suas aplicações por namespace, porque a forma que a gente fez até o momento está funcionando muito bem, vai continuar funcionando, tem muitas empresas que trabalham dessa forma, mas a gente pode melhorar. Melhorar que forma? Adicionando namespace, separando nossas aplicações. E é exatamente isso que nós vamos ver a partir de agora.

---

← [Usando PVC na prática](../m06-volumes-e-persistencia/f423-m06-a04-usando-pvc-na-pratica.md) · [Criando e Removendo namespaces](../m07-namespaces/f423-m07-a02-criando-e-removendo-namespaces.md) →
