---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Prática"
aula: 3
titulo: "Atualização versão da aplicação no K8S"
duracao: "05:15"
status: transcrita
conteudo_id: 17814
video_id: "13fc8961-eed4-477d-a318-63b1a958790e"
temas: []
---

# Atualização versão da aplicação no K8S

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Prática](f423-m03-pratica.md)

← [Testado aplicação real no K8S](../m03-pratica/f423-m03-a02-testado-aplicacao-real-no-k8s.md) · [Comandos de Rollout (desfazer atualização)](../m03-pratica/f423-m03-a04-comandos-de-rollout-desfazer-atualizacao.md) →

## Transcrição

**[00:00]** Então vamos agora atualizar essa aplicação e ver que ela realmente continua disponível. Então ela vai atualizar a versão e até interessante porque em alguns casos aqui vai ser interessante porque essa aplicação hoje ela tem uma cor, um background de fundo aqui. E na atualização eu simplesmente mudei a cor de fundo. Então você vai ver que ora ela vai estar na cor antiga, ora vai estar na nova. Então ela tem esse processo aí que você consegue ver o seu deploy acontecendo. Então vamos ver isso na prática como funciona. Uma das formas seria eu simplesmente vir aqui no nosso arquivo aqui de deployment e mudar a versão para v2. Porém isso aí ele ia recriar os nossos pods. O que eu quero fazer? Eu quero simular um processo de deploy.

**[00:45]** Vou fazer diretamente aqui pela linha de comando. Vou deixar rodando aqui. Minha nova guia. Dividir aqui em dois. Beleza. Aqui eu vou usar um watch. Eu tenho esse comandinho aqui. Watch. Vou passar o tempo de "-2", e eu vou fazer aqui um kubectl get pods. Ele vai ficar atualizando aqui só pra mim ver o que tá acontecendo. Tá aqui. Beleza. Então tem que ter os nossos três pods ali, a gente vê o tempo deles, a quantidade de vezes que iniciaram, e se estão disponíveis ou não, available ou não. Perfeito. Então agora como que eu atualizo? Uma das formas é fazer isso diretamente por linha de comando. Então kubectl, aí que eu vou fazer? Atualizar a imagem. Qual imagem que eu vou atualizar?

**[01:36]** Eu vou pegar aquela nossa usuário lá, que é o FGTI, que é o meu usuário lá do Docker Hub, que você coloca o seu. Qual que é o nosso... É pra gelar, se não me engano, é APK8S. Se não for, ele vai dar um erro aqui. Mas na dúvida, é só conferir aqui, ó. APK8S app. Atualmente tá aqui essa imagem, só que agora eu vou colocar a V2. Na dúvida da imagem, você vem aqui, ó, no Docker Hub. Vem aqui, tem aqui as tags. Essa daqui, ó. Então eu vou pegar essa tag. Que é a versão 2. Volto aqui. Então aqui em vez de colocar latest. Eu não coloco nada por padrão. Ele coloca a latest. Então eu vou colocar a nossa 2. Opa. Deixa eu ver o que eu fiz de errado. Set image.

**[02:34]** Ah sim. Muito bom ter acontecido isso. Faltou algo muito importante aqui. Eu tenho que falar o que eu estou mudando. Não basta simplesmente mudar. Eu tenho que falar o que eu vou mudar. Qual que é o nome do nosso deployment. Qual que é o recurso que eu estou mudando. Então eu vou mudar um. Um svc. que é um service, eu vou mudar um deployment, um pod, eu vou mudar um... Enfim, eu tenho que especificar o que eu estou mudando. O que eu estou mudando aqui? No caso, é um deployment. Deployment. Qual que é o nome do nosso deployment? Basta simplesmente conferir aqui. O nome do nosso deployment é esse daqui. Então, qual que é o nome do nosso deployment? Então, kubectl set image, o recurso, deployment, o nome do nosso deployment, porque eu posso ter vários deployments, certo? E aqui eu passo a nova imagem. No caso a imagem com a nova versão. Tá atualizando.

**[03:26]** Opa. Deixa eu ver aqui. Agora ficou outro erro. Tipo. Assim aqui ó. O que eu tenho que fazer ó. Eu tenho que vir aqui ó. Passar o nosso seletor. Pra falar que eu vou mudar a imagem desse cara. Aqui tá o quê? O app seletor dele ó. O label dele. Então eu tenho que vir aqui. Lembrando que esse aqui não é só pra gente testar. Esse aqui é algo que você vai fazer no teu dia a dia. Pronto. Ó lá. Veja que tá atualizando aqui ó. Ó, ele tá criando a nova. Tá criando a nova. Olha lá, tá criando e terminando na outra. Veja que ele tá matando uma. Primeiro cria, então quando ele tá pronto, aí ele vai criar a nova.

**[04:12]** Então eu só atualizo aqui algumas vezes. Ó, algumas vezes vai cair numa, outras vezes vai cair noutra. Aqui tá dando um probleminha no meu... Deixa eu ver aqui, ó. Aqui, ele acabou desconectando. Mas enfim, aí é por conta do meu port forward. Não tem nada a ver com a aplicação. Ela vai estar disponível. Veja que agora tá verde. Acho que já atualizou em todas. Então todas aqui já estão com a V2. Veja que é um background diferente, mas... Hora ele ia estar na versão V1, hora ia estar na versão V2, Hora ia estar na versão V1, hora ia estar na versão V2. Então ele ia fazendo essa troca. Mas o principal ponto foi isso daqui, que a gente conseguiu fazer o nosso watching. Ele sempre manteve três pods disponíveis. Então ele só matou um pod quando o outro já estava disponível. Então, ou seja, quando lançou esse novo pod aqui com a nova versão, aí sim ele matou outro. De forma que ele garantiu que tinha sempre, no mínimo, três pods rodando. Isso é bem importante.

**[05:05]** Para manter a alta disponibilidade, manter nossa aplicação sempre disponível mesmo em uma atualização. Isso é algo muito importante e foi feito com sucesso.

---

← [Testado aplicação real no K8S](../m03-pratica/f423-m03-a02-testado-aplicacao-real-no-k8s.md) · [Comandos de Rollout (desfazer atualização)](../m03-pratica/f423-m03-a04-comandos-de-rollout-desfazer-atualizacao.md) →
