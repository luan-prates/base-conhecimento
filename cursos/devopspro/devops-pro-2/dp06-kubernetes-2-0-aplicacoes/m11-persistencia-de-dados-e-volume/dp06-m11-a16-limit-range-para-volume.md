---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 16
titulo: "Limit range para volume"
duracao: "05:55"
status: transcrita
conteudo_id: 771
video_id: "aedc736c-07d0-4066-98b0-99f77be3fda1"
temas: []
---

# Limit range para volume

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Exemplo - NFS Storage - Deploy com Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a15-exemplo-nfs-storage-deploy-com-volume.md) · [Resource Quota pra Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a17-resource-quota-pra-volume.md) →

## Transcrição

**[00:00]** Agora, eu quero voltar com você a um conceito que a gente já viu antes, mas agora eu quero falar ele relacionado ao volume, que é o limit range, onde eu consigo limitar a quantidade de recursos que o pod vai utilizar para criar toda a especificação dele. Então, com o limit range, a gente já viu como limitar recursos de CPU, tanto o Request quanto o Limit, o máximo e o mínimo, e a gente também já viu como fazer isso em relação à memória. Agora eu quero mostrar para você como fazer isso em relação a volume. Então, vamos fazer isso aqui. Eu vou compartilhar aqui a minha tela de novo, eu vou abrir aqui o meu vs code e aqui a gente está utilizando 4 gigas como storage a gente requisitou aqui o uso de 4 gigas eu vou fazer o seguinte eu vou deletar aqui nesse depoer agora usando aqui o delete-f deployment porque não adianta nada eu tenho aqui já criado e criar o limit range depois a gente já viu isso já que ele é um recurso de admissão e faz parte do admission controller então ele entra em ação quando você cria uma solicitação nova, quando você vai criar um recurso novo.

**[01:27]** Então eu vou ver aqui e a gente vai voltar no VS Code e criar um Limit Range. Vou botar aqui Limit.yaml, certo? E a gente vai fazer aqui a mesma coisa. apelidversion, botar aqui o v1, kind botando aqui o limit range, metadata, vamos colocar aqui o name como storage limit e aqui a gente vai colocar o spec certo? definir aqui os limits definir aqui o type como o persistent volume claim então eu vou limitar aqui o persistent volume claim especificamente, não vai ser mais o pod e nem o container e eu vou botar aqui um máximo de storage.

**[02:31]** Vamos botar aqui 6 GB. E um mínimo de 4 GB. Vamos botar aqui um mínimo de storage de 4 GB. Que foi o que a gente utilizou antes, né? Vou botar aqui dessa forma. E aí eu vou fazer o seguinte, eu vou mudar aqui de 4 para 3. Vou vir aqui, kubectl, apply primeiro lá no limit, certo? Para ele criar aqui o limit range. Aí o kubectl, get limit range. Opa, faz certo, dá certo, né?

**[03:17]** kubectl, get limit range. Opa, faz certo que dá certo né kubectl get a cadeia que que eu vi aqui a bota em vírgula aqui no cara agora sim faz certo que dá certo kubectl describe limit range não a ele agora Limit Range Ele agora está aqui Deixa eu diminuir aqui um pouquinho Para a gente ver melhor Está aqui, botei o limite de Storage Resource Storage Ele mostra aqui para mim Storage mínimo e máximo Certo? E agora vamos aplicar aqui Eu especifiquei aqui 3 GB Ele vai bloquear Ele tem que bloquear CUBICTR Apply Menos F Deployment Executo aqui Olha lá, ó Já deu erro Aqui, ó E já deu erro por quê?

**[04:17]** Porque eu fui solicitar aqui Um request de 3 gigas E o mínimo é 4 Pô, se eu botar aqui Pô, tranquilo então não tem aqui 10 né eu vou quero saber eu vou estourar mesmo esse esse lance de história jogo aqui ela dá ruim de novo porque porque eu botei mais não pode eu tenho que botar ali entre 4 e 6 então cara para para a galera que gosta de pedir lá storage direto, não sabe como primeiro provisionar ali, ver quanto que precisa realmente, quer botar ali um valor absurdo, você consegue limitar com o limit range. Isso traz economia quando a gente fala de Cloud Provider, quando a gente fala em relação à nuvem.

**[05:08]** Então, aqui, coloco aqui, beleza? Cube CTL, Get Pod. Está rodando. Cube CTL, Get PVC. Beleza? Cube CTL, Get PV. Funcionou. Por quê? Porque eu obedeci a regra do limit range, certo? Então, cara, o limit range ajuda não só na hora de provisionar recurso de CPU e memória, mas também em relação a storage limitando o PVC. Agora vou deletar aqui tudo, certo? Porque a gente vai ver no próximo vídeo como trabalhar com o resource quota, que é a limitação por namespace.

---

← [Exemplo - NFS Storage - Deploy com Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a15-exemplo-nfs-storage-deploy-com-volume.md) · [Resource Quota pra Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a17-resource-quota-pra-volume.md) →
