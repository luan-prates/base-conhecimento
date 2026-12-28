---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Boas práticas e dicas"
aula: 7
titulo: "Conclusões, Dicas e Próximos Passos"
duracao: "10:01"
status: transcrita
conteudo_id: 16352
video_id: "61743fc9-96b1-404e-813f-c6fc1d4078d1"
temas: []
---

# Conclusões, Dicas e Próximos Passos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Boas práticas e dicas](f418-m10-boas-praticas-e-dicas.md)

← [Deduplication](../m10-boas-praticas-e-dicas/f418-m10-a06-deduplication.md)

## Transcrição

**[00:00]** Muito bem, então a nossa jornada do RabbitMQ chega ao fim. Ainda nesta aula, eu quero passar algumas dicas para o pós-curso, o que você deve fazer em termos do que é necessário estudar, o que é necessário você continuar se especializando, para que de fato você domine cada vez mais essa ferramenta. Então, nesta aula, eu vou passar uma série de dicas sobre vários pontos do Web Team Q que vai servir como material de estudo fora desse curso. Vamos lá. Vamos começar pela parte da autenticação, autorização e controle de acesso. Durante o curso nós utilizamos um usuário irrestrito, ele podia fazer qualquer coisa, o admin-admin criado lá com o container mais Docker, mas em produção nós vamos ter necessidades mais finas, mais granulares, porque nós não vamos querer ter apenas um usuário irrestrito, nós vamos querer restringir, principalmente se você tem uma malha grande de microserviços, uma arquitetura mais complexa, para evitar que numa falha de segurança você exponha todo o seu RabbitMQ, porque veja, seus dados estão transitando por essa ferramenta.

**[01:13]** Então é muito importante criar usuários limitados com as suas devidas permissões, aí você limita as filas que eles podem ver, criação de filas, criação de exchanges, criação de policies, restrições ali dentro do management. Dê uma olhada aqui nessa parte de autenticação, autorização e controle de acesso. Além disso, é mostrado aqui como integrar o Web Team Q com ferramentas que trabalham com o Alt-2, então você pode fazer a integração com o login do Google com outras ferramentas, se você tem alguma ferramenta de autenticação que trabalha com o PgConnect também vai ser possível fazer então você loga por essa ferramenta e não precisa logar ali pelo management até mesmo com o LDAP que é usado lá dentro dos Windows Servers, né? Enfim, eu deixo aqui essa parte da documentação para que vocês deem uma olhada Outro assunto importante é monitoramento.

**[02:07]** Não tem o que fazer. Você vai colocar o RabbitMQ em produção, você vai ter que monitorar o que está acontecendo com o cluster, com os nós, com as filas, com as exchanges, colher métricas envolvendo CPU, memória, uso de disco, falhas que estão acontecendo, enfim. É crucial para que a gente mantenha e para que a gente vá adequando essa ferramenta às necessidades da empresa. Porque é muito comum que você faça uma configuração inicial estimada e essa configuração não esteja atendendo, então talvez você tenha que aumentar o número de nós, trabalhar com federação, usar às vezes um show para poder te ajudar, e você só vai saber isso se você tiver esses dados.

**[02:58]** Então, é muito importante trabalhar com monitoramento. Aqui na documentação, ele vai mostrar uma combinação do Prometheus que vai colher esses dados e o Grafana que você consegue fazer os gráficos e ir pegando esses dados do Prometheus ou Prometheus. Então dê uma olhada nessa parte aqui também que é bem legal na documentação. E agora eu quero falar sobre clusterização, ou como que nós vamos implantar, a forma que nós vamos implantar o Web Team Micro. Nós temos três formas aqui durante o curso. Nós temos um cluster, a federação lá nos plugins, e o Shavuot também nos plugins.

**[03:48]** Nós podemos usar cada uma dessas abordagens de forma isoladas ou combinadas, por exemplo, às vezes eu quero montar um cluster com vários nós, mas eu quero mais alta disponibilidade ainda, então posso criar uma federação em multi-regiões para que se em uma região falhar, eu continue usando o ReptMQ em outra região. Então você pode usar Cluster e Federation. Às vezes você vai ter apenas um nó, que é o caso de muitas empresas, que é suficiente, você não tem uma alta disponibilidade, mas dá para poder garantir uma performance legal. E aí você usa ali o ShowRoll para fazer uma cópia da migração de mensagens entre virtual hosts, enfim. Pense muito bem essa parte, então recomendo essa parte aqui do guia da clusterização, e tem esse guia aqui também, do Reliability Guide, que é o guia de confiança do ReptMQ.

**[04:48]** Nós vimos aqui durante o curso, olha só. Os X e as confirmações, clusterização nós vimos também, replicação de filas e streams, publishers e consumers, Publishers e Consumers. Alarmes não vimos também, mas é um assunto também muito importante para você ser notificado sobre o que está acontecendo no ReptMQ, que eu falei anteriormente do monitoramento, métricas e health checks para a gente garantir a saúde. Então fica outro guia aqui. Mas vamos falar sobre ReptMQ em produção. Tem várias formas de colocar Rep RabbitMQ em produção. Tem várias formas de colocar o RabbitMQ em produção. Você pode usar um serviço gerenciado ou implantar por você mesmo.

**[05:35]** Vamos pegar o caso das três Big Clouds, AWS da Amazon, Azure da Microsoft e Google Cloud da Google. Todas elas permitem que você coloque o ReptimeQ. Você pode colocar, inclusive, com containers gerenciados instalados por você mesmo. Todos eles têm serviços gerenciados. Você pega a imagenzinha Docker ali e joga para ele lá e você faz a sua configuração. Mas você pode apegar o serviço do ReptimeQ gerenciado pela cloud sem que você tenha que ter a dor de cabeça de ficar provisionando isso. É o caso, por exemplo, da AWS, que já fornece um Amazon MQ, que por debaixo dos panos tem o Raptor MQ. Então já é uma opção interessante.

**[06:21]** E aí você pode ter máquinas mais modestas ou máquinas mais robustas, dependendo do seu contexto. Agora, por caso de uma Azure ou de um Google Cloud, nós poderíamos utilizar o Cloud AMQP, que é uma cloud especializada em mensageria e uma das ferramentas que eles fornecem é autogerenciada o RabbitMQ. Mas o legal é que esse Cloud MQP, na verdade, ele tem integração com a AWS, com a Azure e com o Google Cloud. Então você pode provisionar dentro dessas Big Clouds conectado com a Cloud do MQP. Também recomendo o blog deles porque eles postam artigos muito legais explicando o fundamento do ReptMQ e também as novidades que vão acontecendo.

**[07:15]** Eu costumo sempre acompanhar os artigos deles aqui, são muito legais. Inclusive, nessas outras clouds, eles costumam funcionar como uma extensão. Você instala uma extensão lá dentro da cloud, escolhe qual é o plano, e você já sai com o RabbitMQ para poder usar sem preocupar como ele está rodando, enfim, isso é preocupação da própria cloud. Mas você pode fazer self-hosted, você pode instalar sem dock no seu servidor, não tem problema nenhum. Teve uma época que não tinha containers nem nada do tipo e o Web Team Q funcionava muito bem. Você pode pegar qualquer cloud do seu interesse também e colocar da forma que você quiser, com ou sem Docker. Isso é perfeitamente possível. Ou num cenário mais complexo que você queira provisionar o Reptime Queue aí você pode usar um Kubernetes aí recomendo que você use Helm e Shards do Reptime Queue que você já tem aqui as configurações já prontas para poder provisionar os famosos pods do ReptMQ e ainda você poderia usar uma ferramenta que é muito legal também que é o KEDA, que é o Kubernetes Event Driven Outscaling.

**[08:35]** Ele tem aqui uma parte de scalers para ReptMQ que você consegue fazer o seu ReptMQ ficar elástico. Então você pode instalar o seu ReptMQ ali com o Helm Shards no Kubernetes e usar o Keda para poder fazer a escala dele, enfim. Isso aqui é um material que vai servir para os próximos passos para você poder ficar ainda mais craque com o ReptMQ, se especializando em questões de produção e configurações mais precisas. Essas eram as dicas que eu tinha para passar, dicas para você poder ir bem além e dominar ainda mais o RabbitMQ. Agradeço muito a sua presença, muito obrigado mais uma vez por ver mais uma formação aqui no Full Cycle e por prestigiar também o nosso trabalho e o meu trabalho aqui dentro.

**[09:29]** Espero que você tenha gostado e seguido firme aqui na minha jornada. Se você chegou até aqui, eu tenho certeza que você domina agora o Web Team Q nos seus fundamentos básicos e vai conseguir gerar muito valor para as empresas e para a sua carreira também então continue acompanhando as formações aqui da Fullcycle, desejo um grande abraço para vocês, vocês podem me procurar nas redes sociais ou dentro dos canais da Fullcycle com o arroba argentinaluiz, então até a próxima pessoal, tchau!

---

← [Deduplication](../m10-boas-praticas-e-dicas/f418-m10-a06-deduplication.md)
