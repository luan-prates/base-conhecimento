---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 21
titulo: "Destruindo tudo"
duracao: "03:55"
status: transcrita
conteudo_id: 11792
video_id: "c8cff430-b48b-4763-85ec-47b045e92588"
temas: []
---

# Destruindo tudo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [Security group](../m03-aws/f314-m03-a20-security-group.md) · [Introdução](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a01-introducao.md) →

## Transcrição

**[00:00]** Mas antes da gente continuar, vamos fazer o seguinte, cara. Eu não quero que você seja cobrado aí indevidamente em relação ao que a gente criou até agora. Então, vamos fazer o seguinte. Eu vou junto com você fazer aqui toda a eliminação desses recursos de infraestrutura que a gente criou, certo? Então, vamos voltar aqui à tela. Deixa eu ver aqui. Vamos deletar aqui primeiro as nossas instâncias EC2. Então, vamos ver aqui em EC2, certo? Vou pegar aqui as nossas instâncias. Vou selecionar aqui todas elas. Vou terminar a instância. Beleza, terminar aqui. Beleza, e já começou aqui o processo de eliminação. Eu vou matar aqui também o nosso NAT Gateway, certo?

**[00:47]** Vou deletar aqui. Vou dar um delete nesse cara e vai começar a deletar. Quando ele terminar de deletar aqui o NAT Gateway, eu também preciso ver aqui em Elastic IPs, que é o IP que ele provisionou lá para o NAT Gateway. Deixa eu ver se eu já consigo fazer aqui um release. Ele diz que não pode. Vamos esperar aqui o NAT Gateway ser eliminado. Deixa eu ver aqui. Deixa ele terminar. Aqui, ele acabou. Agora, eu vou vir aqui em Elastic IP. Vem aqui, dou um release. Cadê? Cadê? Cadê? Ele está falando que ainda não eliminou.

**[01:34]** Cadê a association ID? Vamos ver aqui o meu network, o meu NAT Gateway. Está aqui como deleted. Deixa eu dar mais um tempinho aqui. Enquanto isso, eu vou fazer o seguinte. Eu vou vir aqui na minha VPC e vamos ver se ele vai deixar eu deletar aqui direto. Vamos ver aqui. Vem aqui, delete. Beleza, ele vai deletar. No caso aqui, vai ter o NAT Gateway, também deletou. Vamos ver se agora eu consigo tirar aqui, fazer a liberação. Aqui está dizendo que ainda está. Deixa eu ver o que tem aqui. Deixa eu ver se tem aqui ainda... As minhas máquinas já não estão mais rodando.

**[02:21]** Deixa eu ver aqui o meu NAT Gateway. Está aqui como deleted. Vamos lá, meu filho. Deixa eu ver aqui o IP, se eu consigo tirar. No caso, deixa eu voltar aqui para a VPC. Vamos lá. Elastic IP, release. Reboot the association by using the resource. Ué! Está aqui. Cadê? Cadê? Cadê? Cadê? Cadê? Vamos lá. Beleza. Ah, aqui embaixo. Pegar aqui. Cadê o associate primary IP?

**[03:08]** Ah, esse é esse IP mesmo. Deixa eu ver se não é esse aqui. É ele mesmo. Vocês vão ver como é que com terraform é mais fácil fazer isso. Deixa eu ver aqui. No caso, já está deletado, filhão. Vamos lá. Release. Ah, agora ele foi. Agora ele deixou. Beleza. Show de bola. Vocês vão ver que com terraform é mais tranquilo fazer isso. Mas, beleza. A gente deletou aqui toda a informação que a gente tinha. E agora você não vai ser mais cobrado em relação a isso. Vamos agora entender como fazer a criação do Kubernetes com o EKS para continuar com a entrega da nossa aplicação.

---

← [Security group](../m03-aws/f314-m03-a20-security-group.md) · [Introdução](../m04-criando-manifestos-e-deploy-no-aws-eks/f314-m04-a01-introducao.md) →
