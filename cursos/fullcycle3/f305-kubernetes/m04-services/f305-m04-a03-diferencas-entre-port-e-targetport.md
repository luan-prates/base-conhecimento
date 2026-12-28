---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Services"
aula: 3
titulo: "Diferenças entre Port e targetPort"
duracao: "05:34"
status: transcrita
conteudo_id: 6856
video_id: "ad977d9d-65b1-48c6-a08c-ccadd4015b3e"
temas: []
---

# Diferenças entre Port e targetPort

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Services](f305-m04-services.md)

← [Utilizando ClusterIP](../m04-services/f305-m04-a02-utilizando-clusterip.md) · [Utilizando proxy para acessar API do Kubernetes](../m04-services/f305-m04-a04-utilizando-proxy-para-acessar-api-do-kubernetes.md) →

## Transcrição

**[00:00]** Bom pessoal, antes de a gente seguir para o nosso próximo serviço, eu quero passar um detalhe aqui muito importante pra vocês. Até agora o que a gente fez no final das contas foi o seguinte, nós fomos aqui no nosso serviço, a gente mandou ele cair em uma porta 80, a porta 80 é a porta que a nossa aplicação está sendo liberada. Mas e quando nós temos uma aplicação mais rebelde e essa aplicação rebelde aqui, ela roda na porta 8000. Mas eu quero que quando alguém acesse o meu serviço, ela acesse pela porta 80. Como que isso é possível? Então entendam que existem duas coisas diferentes, uma coisa é o meu serviço, outra coisa é o meu container. Eu posso acessar o meu serviço para a porta 80 e quando eu acessar esse serviço, esse serviço vai me apontar para a porta 8000 do meu container.

**[01:01]** Então são duas coisas diferentes aqui nesse caso. Então aqui, só pra você saber, eu já gerei uma versão 3 aqui e essa versão 3 já está rodando com a porta 8000, não mais com a porta 80. Então agora se eu for aqui no meu cluster e mudar e deixar a porta 80, o que vai acontecer? Provavelmente a gente vai ter um erro, porque a gente vai acessar o serviço para a porta 80 e ele vai tentar redirecionar o tráfego para a porta 80 do meu container, que não tem nada funcionando. Vamos tentar fazer isso para ver esse erro acontecendo? Vamos! Porém eu vou ter que dar um port forward, eu vou colocar a porta eu vou fazer diferente, port port traço forward, eu vou fazer o seguinte então, eu vou fazer que quando eu acessar a porta, só para não misturar, a porta 9000 da minha máquina, ele vai acessar o meu serviço, o go service na porta 80, só pra você saber, quando acessar a porta 9000 do meu computador, ele vai mandar para a porta 80 do meu serviço, vou dar um enter e está aqui, se eu chegar agora aqui e acessar a minha porta 9000, eu vou colocar aqui a porta 9000, ele vai me mandar para a porta 80 do meu serviço, porém o que acontece? A porta 80 do meu

**[02:42]** serviço está apontando para a porta 80 do meu container, e a porta 80 do meu container não existe, por quê? Porque o meu container está rodando na porta 8000. Como que eu resolvo esse problema? Poder acessar um serviço na porta 80 e fazer com que o meu serviço redirecione para a porta que eu queira dentro do meu container, e é pra isso que nós temos algo que a gente chama de target port, o target port é a porta do nosso container, então todas as vezes que eu acessar o meu serviço na porta 80, ele vai redirecionar para a porta 8000 do meu container, quando eu não ponho nada, ele fala que o meu target port é igual a minha porta, ok? Então por isso que agora eu estou setando ele aqui, então vou fazer o seguinte, eu vou dar um kubectl apply "-f k8s service", e eu vou mudar esse nosso serviço agora aqui, para o target port dele ser a porta 8000, legal?

**[03:54]** Então vamos lá agora, vamos dar de novo um port forward, porta 9000, o que acontece? Quando eu acessar a porta 9000 do computador, ele vai ter que apontar para a porta 80 do meu serviço, e quando eu acessar a porta 80 do meu serviço, ele vai me jogar para a porta 8000 do meu container, onde eu tenho a minha aplicação, vamos lá, ele até atualizou o meu chrome aqui, então está funcionando, então lembre-se galera, port e target port, port é a porta do serviço, não é a porta do seu container, então eu posso criar um serviço na porta 443, quando alguém acessa, eu escolho qual é a porta que aquele serviço vai acessar o container, e essa porta é a chamada de target port, muita gente faz confusão com isso, acaba não entendendo direito, então novamente eu vou explicar somente para garantir, legal? Essa é a porta do meu serviço, esse é a porta do meu container, eu acesso o meu serviço pela porta 80 e ele me redireciona para a porta 8000 de qualquer um daqueles 10 pods que estão rodando aqui pra mim, legal? Se você entender bem essa diferença, você nunca mais vai ter dúvida em relação a esses pontos, isso aí sempre vai acontecer.

**[05:21]** Agora no próximo vídeo eu quero passar algumas curiosidades para você, para a gente navegar pela API do Kubernetes e ter um pouco mais desses detalhes, vamos lá?

---

← [Utilizando ClusterIP](../m04-services/f305-m04-a02-utilizando-clusterip.md) · [Utilizando proxy para acessar API do Kubernetes](../m04-services/f305-m04-a04-utilizando-proxy-para-acessar-api-do-kubernetes.md) →
