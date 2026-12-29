---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Estratégias de Atualização da sua Aplicação"
aula: 10
titulo: "Canary - Prática"
duracao: "04:46"
status: transcrita
conteudo_id: 850
video_id: "829f6bd2-1833-4d52-9948-42ac36596072"
temas: []
---

# Canary - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Estratégias de Atualização da sua Aplicação](dp06-m16-estrategias-de-atualizacao-da-sua.md)

← [Canary - Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a09-canary-introducao.md) · [Considerações](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a11-consideracoes.md) →

## Transcrição

**[00:00]** Bom, então vamos lá. A ideia aqui vai ser justamente fazer o Canary Deployment. Então, o que eu vou fazer aqui, na verdade, né? Eu vou ter aqui a minha aplicação rodando aqui com quatro réplicas, certo? E aos poucos eu vou mudando aqui a versão, né? Eu vou botando aqui a versão, o que é Blue vai virar Green, certo? E por aí vai, aí eu vou trocando. Só que da mesma forma que eu trabalhei aqui com o blue-green, eu não tenho uma implementação nativa aqui do Canary Deployment. Então eu vou ter que trabalhar com os dois deployments da mesma forma. Só que tem um detalhe aqui muito importante. Vamos fazer o seguinte, eu vou alterar aqui já esse manifesto que eu já tenho aqui e agora eu vou trabalhar com tudo 100% no na versão na minha versão atual eu vou botar aqui 10 e aqui no caso o web green ele vai ter 0 certo pô dá para fazer isso a bruxidade para fazer isso sem problema nenhum e um outro detalhe aqui no serviço no serviço ao invés de eu ter aqui no selector com o nome da aplicação e a versão eu vou botar aqui só o nome realmente da aplicação então conforme eu for aumentando aqui o número de réplicas ele vai balancear ele vai fazer a distribuição de carga e balancear aqui os pods do webblue e também do webgreen e aí o que que eu vou fazer aqui eu vou trabalhar só aqui ó o número de réplicas conforme eu quero é e aumentando ali a a quantidade da minha nova versão eu vou diminuindo aqui no webbrew e vou fazendo aqui no

**[01:47]** webgreen então aqui agora vamos lá eu vou aplicar aqui kubectl apply-f deployment ele vai alterar aqui tudo vamos dar uma olhada kubectl get pod eu tenho aqui os meus pods do webbrew se eu tenho aqui os meus pods do webblue se eu vir aqui com o ctrl get all eu tenho aqui o deployment do webgreen só que tudo com zero e se eu vir aqui ó agora e fazer que o refresh eu vou só lá só no blue só no blue e aí agora eu vou fazer o seguinte eu tenho 10 aqui eu vou fazer o seguinte eu vou aumentar aqui, eu vou botar aqui em 10%, né? 10% eu vou tirar aqui o blue, vai ficar com 9, e aqui o green vai ficar com 1. E aí, a cada 10 requisições, uma vai bater ali no green, na minha nova versão e aí eu vou aplicar aqui vamos lá, beleza unchanged, e aí agora, se eu atualizar aqui vamos lá, pá, pá, pá em algum momento ele vai bater no green, viu? bateu no green e aí depois ele começou aqui no blue, agora vamos fazer o seguinte putz, vou alterar aqui de 10, eu vou aumentar pra 30% então, aqui eu vou alterar aqui de 10 eu vou aumentar para trinta por cento então aqui eu vou botar sete na e aqui eu vou botar com três salvo aqui e agora eu vou aplicar a configurei aqui os dois beleza seu real refresh lá agora eu tenho aqui 3, olha lá, vai para o meu Blue, depois ele vai aqui de novo e vai batendo ali, né, 30% e aí eu vou atualizar aqui também beleza atualizei

**[03:51]** agora eu vou fazer aqui o refresh ele está atualiz 8 para ele ficar com 80% aplico aqui na e aí beleza fez aqui eu vou atualizar aqui ó beleza ele vai muito mais agora para o green e aí pô deu tá tudo ok né tudo validado bota aqui zero bota aqui é 10 que é aqui o que eu tinha e aí executa aqui beleza ó agora se eu atualizar vai ser tudo aqui no green beleza então é assim que a gente trabalha com o canary deployment

---

← [Canary - Introdução](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a09-canary-introducao.md) · [Considerações](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a11-consideracoes.md) →
