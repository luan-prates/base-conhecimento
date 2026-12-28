---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "Service Discovery e Consul"
aula: 6
titulo: "Health check e Multicloud"
duracao: "04:43"
status: transcrita
conteudo_id: 7257
video_id: "544f8513-2e0a-4e11-a665-1922d5f499c0"
temas: []
---

# Health check e Multicloud

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [Service Discovery e Consul](f316-m06-service-discovery-e-consul.md)

← [Service registry](../m06-service-discovery-e-consul/f316-m06-a05-service-registry.md) · [Agent, Client e Server](../m06-service-discovery-e-consul/f316-m06-a07-agent-client-e-server.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior a gente acabou falando um pouco melhor sobre o console, né? A gente entendeu, a gente teve uma visão geral e agora eu quero continuar para falar contigo sobre Health Check ativo e também um ponto super importante quando a gente está falando do console, que é o seguinte, né? Como que ele consegue rodar, como que ele consegue, no final das contas, registrar e gerenciar tantos serviços, como que ele consegue trabalhar com o Service Mesh, esse camarada aí, ele roda somente no seu servidor, somente num cluster, como é que funciona tudo isso? Então, vamos entender um pouquinho, mais um pouquinho do Consul aqui nesse vídeo. Seguinte, galera, vamos falar um pouco sobre health check ativo. O grande ponto que a gente tem que entender é que o consul ele tem agente, tá?

**[00:49]** Então, ele tem um camarada que fica rodando dentro de cada servidor, legal? E na configuração desse agente, no final das contas, o que que acontece? Existe uma configuração falando pra ele ficar acessando tal endereço então tal URL tá um endpoint ou uma porta TCP não interessa ele fica fazendo a verificação e a partir do momento tá que esse cara para de responder automaticamente ele vai informar ao console server falando que serviço tá fora do ar. Então, o que acontece? Essa imagem eu tirei do próprio site da console. Se você verificar ali, a gente tem ali três console servers. Esses servers, eles ficam ali se falando e se replicando todos os serviços o tempo todo.

**[01:37]** Legal? Mas o que acontece? Os camaradas que estão ali embaixo são serviços que estão rodando ali localmente, né? Que ficam informando o tempo todo a disponibilidade desses caras pro Consul Server. Então, vamos imaginar que acontece o seguinte, aquele servicinho, aquele quadradinho ali debaixo ficou fora do ar, né? Então, o que que acontece? O Consul, ali localmente, ele detecta que esse serviço está fora do ar e informa o console server. Então, esse é um erro, uma confusão que algumas pessoas têm, que pensam que o console server tenta ficar acessando o client o tempo todo para verificar se aquele serviço está no ar, mas não, tá? O próprio agente, o próprio client do console que está instalado em cada server, esse cara localmente faz a verificação para ver se esse cara está saudável.

**[02:32]** Se não estiver, ele avisa o console server e o console server tira esse camarada do registry caso esse cara esteja fora do ar. Legal? Então isso aí é importante você entender. Tem algumas ilustrações né ele botando pontinho preto tirando pontinho preto então ele vai sempre avisando aí para gente legal um outro ponto importantíssimo aqui de você conseguir entender é o seguinte o cônsul além de ele ser multilinguagem independente de plataforma ele roda no Linux eleente de plataforma, ele roda no Linux, ele roda no Mac, ele roda no Windows, ele roda no Solaris, ele roda em tudo quanto é lugar. O que que acontece aqui com o console? Ele também, ele é multi cloud. Então vamos imaginar que eu posso ter ali, né, minhas aplicações rodando na AWS e o console tá ali. Eu posso ter aplicações rodando no AWS e o consul tá ali eu posso ter aplicações rodando no Azure no GCP eu posso ter aplicações rodando no Kubernetes eu posso ter aplicações rodando em tudo quanto é lugar e os consuls eles conseguem se falar tá e conseguem manter a consistência desses registros e uma coisa que é muito interessante inclusive em tudo isso é, é que o console tem conceito de data centers, tá?

**[03:47]** Mas quando a gente está falando, inclusive, em data centers no console, não é que a gente tem um console que vai gerenciar um data center, nada disso. Basicamente, um data center é um conjunto, é como se fosse um cluster do console rodando em algum lugar, legal? E a gente pode fazer com que a gente gerencie esses vários data centers para que o Consul tenha o resultado que a gente consegue ter, legal? Então, essa que é uma ideia. Então, hoje em dia, a gente já vê falar muito sobre Multicloud, sem dúvidas, o Consul é uma ferramenta que pode te ajudar bastante quando a gente está falando aí desse assunto. Legal? E no nosso próximo vídeo, eu quero que você entenda alguns conceitos super importantes aqui, que a gente vai falar sobre o agent, o client e o server.

**[04:37]** Maravilha? Então, até o nosso próximo vídeo, vamos falar desses caras aí.

---

← [Service registry](../m06-service-discovery-e-consul/f316-m06-a05-service-registry.md) · [Agent, Client e Server](../m06-service-discovery-e-consul/f316-m06-a07-agent-client-e-server.md) →
