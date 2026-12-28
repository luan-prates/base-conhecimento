---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 4
titulo: "Health check"
duracao: "06:51"
status: transcrita
conteudo_id: 9074
video_id: "3e0d37bb-6c0b-4581-8e9e-7ce5307327dc"
temas: []
---

# Health check

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [Proteger e ser protegido](../m04-resiliencia/f324-m04-a03-proteger-e-ser-protegido.md) · [Rate limiting](../m04-resiliencia/f324-m04-a05-rate-limiting.md) →

## Transcrição

**[00:00]** Pessoal, a gente falou sobre proteger e ser protegido no nosso vídeo anterior, e agora a gente vai falar sobre um assunto que todo mundo sabe que existe, mas no final das contas acaba deixando isso de fora, que é o Health Check. O que esse camarada é? É checar realmente a saúde dos nossos sistemas. Se você não tem um sistema saudável, se você não tem uma forma de verificar se o seu sistema é saudável, como que você vai poder tomar decisões sobre o que está acontecendo? Então basicamente o que é o Health Check?

**[00:46]** Basicamente é uma forma de você conseguir verificar o quão saudável está o seu sistema, porque no final das contas, sem sinais vitais, não é possível saber a saúde de um sistema. A gente precisa saber a todo momento, e o muito louco é que quando a gente fala em um sistema, não é somente no seu software, mas é tudo que o seu software usa. Eu vejo hoje em dia muita gente rodando o Health Check para ver se o sistema dele está de pé, mas o sistema dele conecta com um monte de banco de dados, então o Health Check tem que bater nele e tem que bater nos bancos de dados para conseguir verificar. Ou seja, tudo que for Health Check, ele tem que passar por todas as dependências para garantir que tudo que ele vai utilizar vai estar no ar e com saúde, beleza?

**[01:37]** Um sistema que não está saudável, possui uma chance de se recuperar caso o tráfego pare de ser direcionado a ele temporariamente. Então o que acontece, galera? Uma coisa que normalmente a gente chama de self-healing, ou seja, autocura, e isso conforme você organiza o seu sistema, conforme você cria o seu sistema, você vai perceber o seguinte, às vezes o seu sistema está com a penga, recebeu muita requisição e ele está tratando essas requisições, mas se você interromper novas requisições de chegar até ele por algum tempo, ele vai processar o que ficou pendente e daí ele vai voltar para o ar normalmente.

**[02:34]** Isso é autocura, então a gente tem que pensar nisso a todo momento. O que muitas pessoas fazem? Às vezes um sistema está ruim, está fora do ar, recebeu um monte de requisição, o cara vai lá, mata aquele pódio, mata aquele server, sobe um novo para conseguir com mais recursos receber as requisições, mas as requisições que estavam sendo processadas são perdidas, as novas requisições estão sendo perdidas também porque ele estava subindo um outro sistema e dá tudo ruim. Então muitas vezes é melhor você fazer o que? Parar novas requisições, processar as requisições que você recebeu até você ficar curado, vamos dizer, para daí você receber novas requisições.

**[03:30]** Então existem diversas formas de self-healing, mas para você conseguir fazer essa verificação, você tem que ter um health check, sem health check você infelizmente não consegue fazer nada, legal? Outra coisa aqui que você tem que pensar é que você tem que ter um health check de qualidade. Como eu falei para vocês, não adianta você testar só o seu sistema, você tem que testar as dependências dele também, mas o que acontece galera? Existem dois tipos principais de verificação de saúde, a gente tem algo que a gente chama de health check ativo e health check passivo, o que isso significa?

**[04:20]** Vamos começar com o health check passivo, o health check passivo funciona da seguinte forma, o sistema naquele momento não sabe como está a saúde dele, aí o que acontece? Quando alguém acessa esse cara, ele consegue ver a saúde, e daí a partir disso ele sabe os sinais vitais, ele sabe como ele vai se comportar de acordo com as regras, legal? E a gente tem o health check ativo, o health check ativo é o sistema que ele mesmo vai se pingar, ou a gente vai utilizar outros sistemas para verificar se esse cara está ativo, ou seja, se esse cara está funcionando bem, e aí se tiver tudo ok, beleza, se não tiver ele já começa com os mecanismos de resiliência, e isso é muito comum, se eu não me engano o endinex por padrão, se você quiser trabalhar com o health check dele, ele é um health check passivo, e se eu não me engano a versão paga do endinex tem a parte do health check ativo, então a gente tem que tomar muito cuidado com relação a isso, se você utiliza por exemplo a kubernetes, a gente tem os probes, onde a gente consegue verificar a cada momento, desde o startup do sistema até o sistema no ar, e eu vejo muita gente comentando isso aí, não utilizando os probes, e aí você nunca vai conseguir

**[06:00]** saber se aquele sistema está ativo ou não, legal? Então meu povo, health check é algo que às vezes é muito subestimado, a galera não sabe realmente a diferença de ativo e passivo, e não consegue entender a necessidade de você ter um health check de qualidade, verificando todas as dependências, para garantir que você tem realmente um sistema que está no ar, então isso aí galera, vocês tem que se ligar, beleza? Próximo vídeo a gente vai falar sobre rate limiting, e como essa estratégia também é extremamente importante para você conseguir trabalhar aí com esses tipos de proteção, legal?

**[06:48]** Um grande abraço e até o nosso próximo vídeo.

---

← [Proteger e ser protegido](../m04-resiliencia/f324-m04-a03-proteger-e-ser-protegido.md) · [Rate limiting](../m04-resiliencia/f324-m04-a05-rate-limiting.md) →
