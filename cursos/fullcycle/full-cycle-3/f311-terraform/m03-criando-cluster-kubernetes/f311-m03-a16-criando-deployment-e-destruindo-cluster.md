---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Criando cluster Kubernetes"
aula: 16
titulo: "Criando deployment e destruindo cluster"
duracao: "04:17"
status: transcrita
conteudo_id: 7315
video_id: "cf14f171-cf6c-4522-9953-2fe46f248814"
temas: []
---

# Criando deployment e destruindo cluster

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Criando cluster Kubernetes](f311-m03-criando-cluster-kubernetes.md)

← [Criando Kubeconfig](../m03-criando-cluster-kubernetes/f311-m03-a15-criando-kubeconfig.md) · [Introdução aos módulos](../m04-modulos/f311-m04-a01-introducao-aos-modulos.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente conseguiu acessar finalmente o nosso cluster Kubernetes. Agora a gente vai fazer duas coisinhas somente para garantir que está tudo em ordem, tá? Uma coisa é criar um simples deployment no nosso Kubernetes, tá? E uma outra coisinha também que a gente vai querer fazer é destruir o nosso cluster e todos os nossos recursos para garantir que tudo vai ficar ok, legal? E depois disso a gente vai começar a avançar mais ainda com o Terraform falando sobre módulos e também falando como que a gente pode garantir que a gente não vai perder esse arquivinho querido aqui chamado do tfstate aqui, né? O terraform tfstate onde tem todo o estado da nossa aplicação. Tudo que a gente subiu até agora está aqui. Se a gente perder esse arquivo o terraform não sabe o que a gente já tem, tá? Então essa que é a nossa grande pegada, legal? Então vamos fazer isso que eu acabei de falar aqui pra gente, tá? O nosso querido arquivinho do tfstate é isso aqui, tá galera? Olha só terraform tfstate é esse cara aqui, onde tem tudinho aqui que a gente quer, né?

**[01:18]** Tudo isso aqui sem esses caras a gente não, o terraform não sabe de nada, legal? E agora o que a gente vai fazer? A gente vai criar um deployment, então vamos lá cubectl getall aqui somente pra ele pegar tudo que tem, a gente tem somente o nosso serviço, legal? E agora eu vou dar um cubectl create deploy vou chamar de nginx, menos menos image é igual a imagem do nginx, vou dar o enter, ele vai criar um deployment aqui pra gente, vou dar agora um cubectl get pods e a gente já tem o nosso pod aqui rodando galera, olha que maravilha! E agora eu vou dar um cubectl port forward, legal? Pod barra o nome do meu pod na porta 8181 pra porta 80 do meu pod. Então agora se eu acessar a minha porta aqui localhost 8181, tô acessando o nginx finalmente do meu kubernetes. É isso aí galera, a gente tem que ficar orgulhoso, fizemos tudo bonitinho usando terraform, tá tudo ok, legal? Então agora chegou a hora da gente dar adeus pra esse nosso querido cluster que a gente fez. Como que a gente dá adeus? Terraform

**[03:04]** destroys, quando a gente rodar esse comando ele vai mostrar pra gente tudo absolutamente tudo que ele tem até agora e vai falar Wesley, você vai querer destruir esse cara mesmo? Se você quiser saiba, tudo isso aqui vai embora, você tem certeza? Eu falo, eu tenho certeza, então eu vou dar um yes e a partir de agora galera ele vai começar a destruir tudo, ele vai começar a destruir desde a nossa vpc, desde as nossas route table, ele vai destruir as nossas máquinas, vai destruir o cluster, vai destruir tudo aqui pra gente como se nada tivesse acontecido. E é isso aí que é o grande poder do terraform e a partir de agora se qualquer pessoa quiser utilizar esse terraform que a gente fez, o que que simplesmente faz? Altera as variáveis, bota pra subir e tudo tem que funcionar.

**[03:54]** Basicamente é essa pegada, então a gente acaba essa parte, vamos dizer, esse capítulo aqui do nosso curso, do nosso módulo de terraform e depois disso a gente vai avançar para algumas coisas que vão facilitar demais a sua vida. Fechou? Um grande abraço pra você, tudo de bom e até o nosso próximo vídeo.

---

← [Criando Kubeconfig](../m03-criando-cluster-kubernetes/f311-m03-a15-criando-kubeconfig.md) · [Introdução aos módulos](../m04-modulos/f311-m04-a01-introducao-aos-modulos.md) →
