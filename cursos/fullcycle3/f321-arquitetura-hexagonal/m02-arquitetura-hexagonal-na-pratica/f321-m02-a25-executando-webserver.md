---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 25
titulo: "Executando webserver"
duracao: "05:49"
status: transcrita
conteudo_id: 7018
video_id: "e1d9c17e-98a9-4522-8214-687cd62633f9"
temas: []
---

# Executando webserver

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Finalizando implementação do getProduct](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a24-finalizando-implementacao-do-getproduct.md) · [Trabalhando com DTO](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a26-trabalhando-com-dto.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente já tem essa parada aqui funcionando. Como que a gente pode fazer para brincar e utilizar todos esses recursos? A gente pode fazer algo parecido que a gente fez para o Command Line Interface, utilizando o nosso querido Cobra. O Cobra vai conseguir nos ajudar a gente conseguir trabalhar com o Command Line Interface, mas para a gente subir o nosso web server. Então, o que eu vou fazer aqui para a gente? Eu vou aqui no nosso terminal e eu vou dar um cobra addhttp. Criamos agora aqui o nosso HTTP. Se a gente chegar agora aqui em HTTP, você vai perceber que a gente vai trabalhar com esse cara aqui.

**[00:52]** Agora, esse HTTP de forma geral, ele é o mais simples que a gente pode imaginar. Por que? Porque a gente só tem que rodar o nosso web server e instanciar ali de forma geral os nossos produtos. Então, o que eu vou fazer? Eu vou fazer da seguinte forma, eu vou escrever aqui, server dois pontos igual a make new web server. Ele chamou de server dois para não misturar com o server do Go padrão, mas ele só criou um apelido aqui em cima nos nossos pacotes quando ele importou, mas aquele nosso web server que ele criou. Agora que nós temos o nosso web server, eu vou falar aqui, server, aqui para a gente, na realidade eu vou fazer o seguinte, nesse server eu preciso ter o meu service no final das contas. Então, eu vou fazer o seguinte, eu vou falar aqui, product service é isso aí, eu vou colocar server ponto service é igual a e-comercial product service aqui para a gente, é isso aí, vou dar um fmt.println e vou colocar web server has been started, e aqui eu vou chamar server ponto serve, legal? E a partir disso o nosso web server em tese

**[02:34]** vai subir galera, em tese o nosso web server vai subir. Vamos ver como é que a gente vai conseguir trabalhar com esse cara agora aqui. Eu vou dar um gorun main ponto go, vou rodar inclusive agora aqui a HTTP, que é o nosso parâmetro, vou dar um enter, ele vai baixar e apareceu agora aqui para a gente, web server has been started. Agora a gente tem que ver se realmente conseguiu estartar esse nosso web server. Como que eu consigo fazer esse teste aqui? Eu posso dar um curl, http://localhost 2.8080, a connection refused, vamos ver o que ele está aparecendo aqui para a gente, web server has been started, eu tenho que colocar um barra product, barra product, barra o id que eu vou colocar abc por enquanto, connection, ah, está na porta 8080 desse cara aqui, nosso container não está liberado, então eu vou fazer o seguinte, dentro do meu container eu vou chamar esse cara aqui, deixa eu copiar um desse cara, deixa eu ver como é que está meu docker compose, ah, está na porta 9000, eu vou fazer diferente galera, para a gente não ter erro, eu vou chegar aqui no meu server,

**[04:17]** vou mudar para a porta 9000, melhor, vai ficar mais fácil aqui porque a porta 9000 está aberta para a gente, eu vou rodar de novo, vou subir agora na porta 9000, e não retornou nada, não retornou nada porque provavelmente o header deu not found aqui para a gente, eu vou colocar agora um objeto aqui que a gente estava esperando, vou copiar esse cara aqui que é esse id, vou colar esse cara aqui, vamos dar um enter, vamos ver o que vai rolar, e olha só que apareceu galera, o nosso web server funcionou, então está trazendo aqui para a gente o nosso querido resultado em json, que era exatamente isso que a gente estava querendo, então galera, no final das contas, a gente conseguiu fazer a implementação aqui do nosso web server funcionando em paralelo de forma geral com o nosso command line interface, se eu quiser fazer esse resultado também com o command line interface, eu consigo fazer, se eu quiser fazer utilizando o web server, eu também consigo fazer, mas eu não quero parar por aqui, então eu quero executar as outras funções aí para a gente trabalhar com enable, disable e etc, então a gente vai fazer isso no nosso próximo vídeo, fechado?

**[05:48]** Então vamos que vamos!

---

← [Finalizando implementação do getProduct](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a24-finalizando-implementacao-do-getproduct.md) · [Trabalhando com DTO](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a26-trabalhando-com-dto.md) →
