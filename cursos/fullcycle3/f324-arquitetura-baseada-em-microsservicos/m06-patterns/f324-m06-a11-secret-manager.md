---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Patterns"
aula: 11
titulo: "Secret Manager"
duracao: "09:22"
status: transcrita
conteudo_id: 9335
video_id: "506dd39d-0d33-4d4e-9d38-0bf5ae6ad713"
temas: []
---

# Secret Manager

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Patterns](f324-m06-patterns.md)

← [Transactional Outbox](../m06-patterns/f324-m06-a10-transactional-outbox.md) · [Padronização de Logs](../m06-patterns/f324-m06-a12-padronizacao-de-logs.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou um pouco sobre resiliência e a gente falou sobre essa Transactional Outbox e tudo mais. Agora, eu não sei se você percebeu, tudo o que a gente falou até agora tem alguns pontos super interessantes. Quando você tem apenas um sistema, você tem um banco de dados, dois, sei lá, poucos bancos de dados. Você tem poucas credenciais para trabalhar. Você consegue facilmente rotacionar essa credencial de forma manual. E mesmo assim, de uma forma ou de outra, essas credenciais vão aparecer em algum lugar.

**[00:49]** Seja ou no seu código-fonte, e aí não é legal, porque no seu código-fonte fica hardcoded, então é uma péssima prática, ou num arquivo de .env ou nas suas próprias variáveis de ambiente. Mas o que acontece? E se você tiver 10 microserviços? E se você tiver 100 microserviços? Como que isso funciona? O mais interessante é como que você consegue, por exemplo, rotacionar essas senhas, para de tempos em tempos sempre as senhas forem alteradas e coisas desse tipo. É complexo, né, galera?

**[01:36]** Esse mundo que a gente trabalha, principalmente quando a gente vai para microserviços, a gente tem problemas que a gente não tinha antes. As coisas ficam muito mais dispersas, fica sempre tudo muito mais complicado. E a parte de segurança é extremamente importante, legal? Então por conta disso, eu quero falar para vocês aqui sobre uma solução que de forma geral é padrão, eu recomendo que você utilize mesmo para um único sistema. E esse padrão, esse padrão não, esse tipo de solução, eu vou dar um nome que a própria AWS usa no serviço dela, mas de forma geral existe em todas as outras clouds de forma geral.

**[02:27]** Eu vou chamar esse cara aqui de Secret Manager, por exemplo, a HashCorp tem uma solução chamada de Vault. Como é que funciona esse camarada aqui, galera? Vamos lá. Basicamente, você tem aqui um serviço que armazena suas credenciais, legal? E esse serviço, ele é extremamente confiável, as suas credenciais aqui, elas ficam criptografadas.

**[03:16]** Quem criptografa esse cara aqui? Tem um cara antes desse cara aqui, sei lá, chama KMS, e esse cara aqui faz todo o processo de criptografia. Então o que vai acontecer aqui para a gente? Opa, deixa eu inverter essa pontinha aqui. Esse cara faz todo esse processo aqui de criptografia, mas os seus passwords, eles ficam armazenados aqui. Então, o que vai acontecer? Quando você precisa acessar, sei lá, o seu próprio banco de dados, vou colocar aqui o seu microserviço 1, e você tem aqui, eu estou dando um exemplo de Amazon, tá?

**[04:02]** Você tem aqui o seu RDS, o que vai acontecer? O seu microserviço 1 vai acessar aqui, pegar a sua credencial, por exemplo, PROD barra mais se quer, pega essa credencial, e com essa credencial ele acessa esse camarada aqui. Legal? Então, se você perceber, as suas credenciais, elas não ficaram em variável de ambiente, elas não ficaram em .env, elas não ficaram em lugar nenhum. Essas credenciais, elas ficaram aonde?

**[04:50]** Elas ficaram aqui dentro, e o seu sistema chama. Como esse seu sistema chama? Cara, pode ser via HTTP. Na realidade, via HTTP, eu vou até colocar HTTPS, mas é TLS, né? Então ele pega essa informação, recebe e acessa o banco de dados. Aqui, você fala, poxa Wesley, legal, mas você falou aqui pra mim a parte de rotacionar as nossas senhas, né? E se alguém descobre, foi comprometido, como que eu rotaciono? Eu vou ter que alterar aqui, depois vir aqui e alterar aqui, e eu vou ter que sair alterando em um monte de lugar?

**[05:36]** Então, isso que é muito louco. O que acontece aqui, galera, funciona da seguinte forma, olha só que legal. Vamos imaginar que eu quero rotacionar essa senha. Então, quando eu crio esse serviço aqui, eu já falo que esse cara aqui vai gerenciar a senha do RDS. Agora como que ele gerencia essa senha? Vai funcionar da seguinte forma, olha só que muito louco, galera. Você vai ter uma lambda aqui, vou até mudar aqui, vai, vou colocar dessa forma aqui.

**[06:25]** Você vai ter uma lambda function aqui, que quando esse sistema aqui falar, vamos rotacionar a chave, deu 30 dias, vamos rotacionar a chave de todo mundo? Esse cara bate aqui, falando que vai rotacionar, essa lambda function vai aqui e altera a senha. Sacou? Então, dessa forma, você consegue fazer com que as suas senhas sempre fiquem rotacionadas e você mesmo nunca sabe a sua própria senha, entendeu? Você pode saber a senha inicial, mas você já manda rotacionar, manda ele criar uma aqui e o que acontece, toda vez que esse cara rotacionar, ele manda para a lambda, a lambda altera os dados no seu banco de dados, quando você puxar os dados daqui, o que vai acontecer?

**[07:25]** Simplesmente a senha já vai estar alterada. Então galera, isso aqui é uma super, super, super boa prática para você fazer, nem que você tenha apenas um sistema, porque de forma geral, é bem simples você utilizar esse tipo de recurso. É simples você utilizar esse tipo de recurso, normalmente os cloud providers já dão até a função pronta para você baixar aqui, ou seja, eu quero pegar essa senha, eu uso essa função, eu já recebo um JSON com o usuário, com a senha, com todas as credenciais que eu queria e eu estou feliz da vida, estou super contente para eu conseguir trabalhar com essas opções.

**[08:11]** Então não esqueçam pessoal, toda vez que você estiver rodando, trabalhando com microserviços e você tem muitas senhas, muitas credenciais, o que você vai fazer? Você coloca num lugar, esse cara que rotaciona, você pode falar, rotaciona a senha a cada 30 dias, a cada 15, a cada 50, a cada um mês, imagina cara, você com 100, 200 microserviços rodando e todas as suas senhas sendo rotacionadas automaticamente e você garante que esses dados não são comprometidos. Quanto mais você rotacionar isso, menos chance que você vai ter de problemas com acesso indevido, credenciais, ou o desenvolvedor, sei lá, que botou a senha no código fonte, esqueceu de passar pelo Sonar, deu um skip em algum lugar lá nos seus testes de integração.

**[09:05]** Então esse tipo de solução é extremamente importante, principalmente quando você está trabalhando com microserviços, porque você tem muita credencial e muitos dados para você gerenciar. Beleza? Então está aqui Secret Manager para você.

---

← [Transactional Outbox](../m06-patterns/f324-m06-a10-transactional-outbox.md) · [Padronização de Logs](../m06-patterns/f324-m06-a12-padronizacao-de-logs.md) →
