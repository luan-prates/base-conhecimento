---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 17
titulo: "Resource Quota pra Volume"
duracao: "05:13"
status: transcrita
conteudo_id: 772
video_id: "1f2fa6f6-beb6-41af-b4fc-ecb738874178"
temas: []
---

# Resource Quota pra Volume

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Limit range para volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a16-limit-range-para-volume.md) · [ConfigMap e Secrets como Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a18-configmap-e-secrets-como-volume.md) →

## Transcrição

**[00:00]** Legal, então a gente conseguiu aqui já começar a limitar os recursos utilizando o Limit Range. Mas a gente tem também o Resource Quota que faz a limitação de recursos a nível de Namespace, não a nível de Pod ou de Persistent Volume Claim. Lembrando, Limit Range é uma limitação, é um ajuste mais individual para cada elemento que vai ser requisitado. ajuste mais individual para cada elemento que vai ser requisitado o ressource cota ele é um nível mais não vai ser global mas a nível de nem space né a nível de ambiente que você vai criar eu sub ambiente que você vai criar no seu curso e cobert acaba tendo ali um um efeito global também mas ele afeta ali mais o namespace então aqui que que eu vou fazer eu vou abrir aqui o meu vs code e vou criar agora um resource cota para limitar o namespace eu vou fazer o seguinte eu vou matar aqui esse emitir range a gente não vai usar ele vou utilizar que o mesmo arquivo e amo a estrutura é igualzinha na quando a gente trabalha com risco se corta aqui ver um bota que o kind é definindo como é ressource storage quota certo e aqui eu vou fazer o seguinte spec beleza e aí eu vou botar aqui ó hard da mesma forma que a gente declarou lá atrás o resource quota só que agora eu vou fazer duas limitações eu vou colocar aqui persistente persistente volume

**[01:50]** clã ou seja vou limitar o número de persistente volume no caso aqui não é se é ver certo e aqui no caso eu vou botar como dois só vou limitar que 2% volume clãs e eu vou botar aqui como request na alimentação de request é de história de como deixa eu tá aqui a 100 gigas botar aqui 6 GB, certo? E aí eu vou fazer o seguinte. Aqui eu estou solicitando 5 GB. Eu vou baixar aqui para 3 GB. Para ficar melhor da gente trabalhar. E aí eu vou fazer o seguinte. Eu vou vir aqui e vou aplicar primeiro o meu resource code.

**[02:40]** Cube CTL, Apply, "-f". E aí eu vou botar aqui o meu limit.yaml certo? vou aplicar aqui criou, kubectl apply, menos f deployment, aplico ele vai criar ali os meus pvc o meu pvc e o meu deployment se eu olhar aqui em kubectl get resource quota ele vai mostrar aqui ó, que a quantidade de persistent volume claims eu bati ali 1 de 2 e o request de storage 3 de 6, se eu vir aqui agora e criar né, mais um com sei lá, 4 eu vou botar aqui um persistent volume claim mas eu não vou utilizar é só pra gente botar aqui como exemplo vou botar aqui um pv2 e aqui eu vou botar aqui no caso 3 e vou botar 4 vamos ver o que vai acontecer vou botar aqui o apply o que vai acontecer, vamos ver o que vai acontecer, vou botar aqui o apply o que vai acontecer, vamos ver aqui, ele não deixa, por que?

**[03:50]** porque o limite vai ser estourado, se eu colocar aqui como 2 eu vou botar aqui como 1 vou limitar aqui como 1, que aí vai estar no limite ainda, beleza aplico aqui ele vai deixar deixa eu ver aqui ó CUBCTL GET PVC eu tenho os dois CUBCTL GET PV eu vou ter aqui também os dois os dois persistente volumes e agora eu vou fazer o seguinte eu vou botar mais um aqui. Eu vou criar um terceiro. E vamos ver o que vai acontecer. Ele vai ter que bloquear esse cara. Não vai poder deixar eu criar mais um. Mesmo sendo aqui um giga, vai estar lá naquela cota de 6 gigas. Mas eu vou ultrapassar o limite de número de IPVC.

**[04:44]** Está lá. Excedi. O o limite a 2 e aqui tem 2. Então, ou eu aumento ali o número de persistente volume client que eu posso criar ou ele não vai deixar isso acontecer. Então, cara, tanto o Limit Range como o Resource Cota também vai ajudar você a limitar a quantidade de storage que a galera vai utilizar ali no cluster Kubernetes.

---

← [Limit range para volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a16-limit-range-para-volume.md) · [ConfigMap e Secrets como Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a18-configmap-e-secrets-como-volume.md) →
