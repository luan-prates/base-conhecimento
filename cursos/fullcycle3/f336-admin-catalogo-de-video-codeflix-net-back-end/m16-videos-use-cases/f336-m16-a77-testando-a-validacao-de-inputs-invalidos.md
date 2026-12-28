---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 77
titulo: "Testando a validação de inputs inválidos"
duracao: "19:17"
status: transcrita
conteudo_id: 10148
video_id: "0c42d199-01b8-4f69-a23b-766964e63a69"
temas: []
---

# Testando a validação de inputs inválidos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o NotFound no UpdateVideo](../m16-videos-use-cases/f336-m16-a76-testando-o-notfound-no-updatevideo.md) · [Testando o Update com relacionamentos de gêneros](../m16-videos-use-cases/f336-m16-a78-testando-o-update-com-relacionamentos-de-generos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo a mais uma aula. Nessa aula a gente vai dar prosseguimento aí, nos nossos testes de update vídeo. Na última aula a gente fez tanto o update vídeo, só de informações básicas, como também o update ali, quando não encontra o vídeo, tem que dar um exception. E a gente já estava ajudando esses dois carinhas, está tudo rodando bonitinho. Vamos lá, vamos ver. Rodou, passou, bonitinho, né? Está validando certinho, vamos aqui na nossa pastinha testes, nos nossos testes unitários, na camada de application, nosso vídeo, nosso update vídeo. E nessa aula aqui a gente vai partir, então, para criar os nossos testes, quando a gente recebe inputs inválidos, né? Por exemplo, aqui no meu update vídeo bem simples, eu criei um input, né?

**[00:46]** Com um create valid input. Agora a gente vai criar um carinha para a gente estar trabalhando com inputs inválidos, né? Poxa, se tiver inputs inválidos, como que eu vou fazer esse teste? E aí a gente vai espelhar bastante, na verdade muitos testes aqui vão ser bem espelhados, do que a gente fez aqui no create vídeo. Se eu vier aqui no create vídeo, se eu rolar um pouquinho para baixo, inclusive deixa eu dar um control ponto só para arrancar essas dependências que estão sendo usadas. Eu tenho o create vídeo aqui, na verdade eu posso pegar aqui, vai ser mais rápido, né? Eu tenho o create vídeo e eu tenho o create vídeo throw with invalid, né? Então esse cara aqui é para ele soltar um exception quando for inválido. E aí eu recebo um create vídeo input, que é o input inválido, uma string e aí eu faço o processo aqui, né? Então vai ser a mesma coisa, a string aqui é a exceção ali que eu espero, a mensagem da exceção.

**[01:35]** Então vamos lá, eu vou duplicar esse cara, vai ser bem parecido. Vou chamar esse cara aqui, update videos, throws with when received invalid input. Esse cara vai ter que lançar um exception quando receber um input inválido. Volto aqui também, lançar exception quando receber um input inválido, beleza. E aqui, na verdade ao invés de fazer dessa maneira, a gente vai fazer igual a gente fez no outro ali, vai ser um Terry. E a gente vai ter aqui o nosso member data, na verdade é o nosso class data, né?

**[02:31]** E aí a gente tem até o type. Na verdade, deixa eu pegar lá como a gente fez lá no create video. É o class data mesmo, a gente puxa ele, mas vamos primeiro criar um class data parecido com esse daqui. Vamos ver esse cara aqui. Bom, vai ser realmente parecido, na verdade eu vou pegar só daqui pra baixo. Daqui pra baixo, ok. Porque, bom, os inputs inválidos a gente até tem aqui já alguns inputs, então a gente vai aproveitar essa mesma leva de inputs aqui e vamos lá. Vamos criar aqui o nosso projeto. A gente tem aqui não, o create video vai ser o update video test data generator. Então vamos lá, nova class.

**[03:19]** Update video test data generator. Vou precisar gerar alguns dados aqui. O acesso, né? Belezinha, daqui pra baixo a gente usa o que a gente copiou. Copiei até aqui, vou remover essa galera. Removidos. Vamos lá. Beleza, é um enumerable mesmo. Enumerable, ok. Bom, quatro casos aí, tá tranquilo, acho que já é o suficiente pra gente testar. Vou fazer um for each, vai passar em cada um desses casos. E vamos lá então. Primeiro caso, inválido de inputs, add. Esse inválido de inputs ele vai ser, na verdade, vai ser um objeto.

**[04:07]** Mas aqui vai ser um objeto, aqui vai ser o update video input. Update. Update video input. Aqui mesmo, ok. Ele sai reclamando. Ok, vamos colocar o rating aqui então. Na verdade aqui a gente vai ter que refazer bastante coisinha. Vamos só copiar aqui e ver. Update video input. Primeira coisa é o ID do vídeo, né? E o ID do vídeo eu vou precisar acabar recebendo o ID do vídeo aqui também, talvez.

**[04:53]** Na verdade eu não preciso, né? Eu posso colocar pra ele... Pra qualquer vídeo que ele receba, ele retorne, né? Então aqui o ID pode ser um guide mesmo, randômico, então. Guide. Guide, ok. Guide randômico mesmo. Esse segundo cara aqui eu não sei o que que ele é. É o title, getValidTitle, ok. GetValidTitle. Segundo aqui provavelmente é o description. Na verdade a gente pode tirar essa galera toda aqui. Vamos apagar e vamos criar e recriar. Próximo cara aqui. O próximo cara é o description, então realmente fixture. GetValidDescription.

**[05:39]** Aí depois a gente tem o ano de lançamento, né? Fixture.getValidYearLaunch. Na sequência a gente tem o open-end. Então fixture.getRandomRuling. Depois a gente tem o published, então fix. Também um getRandomRuling. GetRandomRuling. Na sequência a gente tem o duration, então fix.get... Opa, esse já não é, né? Get, vamos direcionar um getValidDuration. É, provavelmente tem, mas eu zoei aqui, né? Então vamos apagar essa galera. GetValidDuration, getValidDuration.

**[06:27]** Ok? E a gente acerta o rating por fim, né? Então vamos colocar aqui um fixture.getValidRating. O que é que está abaixo? getValidRating. Será que eu tenho algo aqui que pega o enum? getEnum. Eu não tenho ainda, né? Um valid... Ah, mas eu... é, getRandomRating. Ok, isso. Por enquanto, né? Vocês devem estar se perguntando, poxa, mas está tudo certo. E realmente, está tudo certo aqui, só para eu duplicar. Ok, depois a gente vai trabalhar para não eles ficarem errados. Mas por enquanto, a gente vai trabalhar com tudo certo, só para conseguir duplicar bonitinho aqui.

**[07:20]** Vamos lá, esse aqui também. Ops, acho que aquele de cima ali eu fui muito além, né? Vamos voltar ele aqui. Na verdade é daqui até aqui. Apenas. Opa, na verdade ainda está suave aqui. Somente o nil aqui dentro. Boa, e esse cara aqui já está. Os quatro então já estão... Belezinha. Vamos voltar aqui. Remover aqui o que a gente de fato não está usando. Ah. Bom, vamos pensar então, né? Title is required, já vamos então mandar um sem title.

**[08:07]** Vamos ver como que vai proceder. A gente vai pegar, na verdade, baseado nos mesmos erros da criação. Description is required. Description é o segundo. Description is required. Title should be less or equals. Ok, então a gente vai pegar um get. Too long. Opa. Get too long title. Beleza. Esse aqui é a description, should be. Então vamos pegar um get too long description. Get too long description. Set too long description. Ok. Get too long description. Belezinha. E é isso. Nosso Data Generator está ok. Vou pegar esse cara aqui. Ah. Should be.

**[08:53]** Esse é o create, né? Esse aqui é o update, então. Traseira. Copy. E aí a gente passa aqui o tipo desse cara. Ah. Belezinha. Então agora, ok. A gente vai receber então aqui dois parâmetros, né? Primeiro vai ser o nosso update. Update video input. Update. Video input. Ok. Update video input. Ah. Vai ser o invalid input. Ok. E o segundo vai ser um string, né? Vai ser a expected exception message.

**[09:41]** Então a gente já fez os dois caras. Bom, aqui então a gente já não... Ah, é. Vai precisar do input video sim. O input aqui. Fixture. Create value input. Ok. Mas não precisa mais. Vou deixar esse cara aqui. O repositório, a gente fez um setup aqui. Mas na verdade eu vou colocar aqui um it. Izane. Qualquer... Opa. Aqui já está um izane. Wiz, na verdade. Aí o izane. E aí qualquer grid que ele receber aqui, ele vai retornar. Vai retornar aquele cara que a gente passou. O nosso example video. Fazer assim só para ficar mais... Beleza. Qualquer guest que ele recebe, né?

**[10:26]** Independente do id. Video model output. Aqui vai ser o invalid input. Invalid input. Belezinha. Video repository verify all. Video repository verify. E verifica se ele chamou o update. Na verdade aqui... Ele vai dar o erro logo na entidade. Então nem vai chegar a chamar o update. Já é para ele retornar o erro aqui. Verify all aqui do repository. Beleza. A gente verifica mesmo se ele chamou. Vamos tirar esses caras daqui. Output nem vai acontecer. Na verdade nada aqui vai acontecer. O que vai acontecer vai ser... A gente vai ter uma action aqui. Em vez de output.

**[11:12]** var action Vai ser igual a esse cara. E a gente coloca aqui. Action should chose exception chose async. Na verdade. E eu tenho que jogar o entity validation exception. Isso mesmo. E com a mensagem. With message. E a mensagem a gente passou. With message. E aí a gente vai passar aquela mensagem ali. Expected exception message. Perfeito até aqui. Esse cara é um await. Que ele vai ser async.

**[11:57]** E aí aqui. Só para a gente garantir também. A gente vai chamar o nosso unitofwork.commit. Para garantir que ele não foi chamado. Unitofwork.commit. Não é o commit. Perdão. Na verdade é o verify. E aí é o commit dentro. Aí que a gente passa o método. X.commit E aí eu quero. Each. Qualquer cancellation token que vier. Cancellation token. E aqui eu passo times. Na verdade never. Esse cara eu espero que ele não seja chamado. E. Boa. Acho que aqui está o nosso teste. Belezinha.

**[12:43]** O nosso teste para os exceptions. E vamos rodar. E ver se realmente o nosso teste aqui. Está dando o resultado que a gente espera. Vamos ver o primeiro espaço. Está tudo certo. E vai lá. Rodando. E não deu certo. Vamos ver o porquê. Expected. EntityValidationException. To be thrown. But no exception was thrown. Oito aqui não falou. Falou. Falou sim. UpdateVideo. E mandou ali. VideoId tal. Title.

**[13:28]** Tal. Description tal. Vamos provar. Que esse aqui seja o description. Gigante. Esperava que a description. Should be less or equal to. Quatro mil caracteres. Vamos ver. Como que está o nosso. UpdateVideoGenerator. Nesse aqui da exception. Description. Description should be less or equal to. GetTooLongDescription. Aqui. GetTooLongDescription.

**[14:13]** Vamos ver lá de novo. Nosso teste. Se ele realmente está usando esse cara. Opa. Não é o UpdateVideo não. UpdateVideoTest. É realmente. Ele pegou o exemplo aqui. Em vez de input. Deu o handle nele. E boa. Vamos ver lá no nosso domínio. Se realmente está rolando. Vamos ver primeiro o nosso use case. Só para garantir ali. Para ver como que ele está fazendo. Use case. Vídeo. A gente tem aqui o nosso UpdateVideo. E aqui o nosso UpdateVideo. É. A gente manda esse update.

**[14:59]** Esse update era para quebrar. Vamos ver se ele está chamando o Validate. Que ao final dele não está chamando o Validate. Ele deveria fazer. Igual aqui. É verdade. Nesse teste. Em específico. A gente. A gente passou o Validate. Ele está para fora. Deixa eu só pegar como a gente fazia no Update. É verdade. O nosso Validate a gente fez aqui do lado de fora. E a gente passou. O vídeo. Enfim. É exatamente esse cara aqui. Que a gente precisa no Update também. É verdade. Mas bom.

**[15:45]** Essa aula. Acredito que eu ia fazer uma outra aula. Mas acredito que vai ser só esse carinha mesmo. Eu ia quebrar essa aula. Mas eu acho que realmente. Fiz o Update. E depois é só passar esse cara aqui. Então nem precisa quebrar em outra aula. Vamos pegar. Eu criei um ValidationRender. Dei um Validate ali no vídeo. Se a atualização tiver algum erro. Eu já mando o Throw. EntityValidationAcception. DerarValidationErrors. ValidationErrors aqui. Vamos lá então. Vamos rolar esse cara. Para ver se vai mudar a aula. Beleza.

**[16:35]** ExpectedException. ToThrow. But DerarValidationErrors. É. Esse é o erro que a gente realmente espera. DerarValidationErrors. Esse cara aqui. Derar. ValidationErrors na verdade. DerarValidationErrors. Vou pegar esse cara aqui só para deixar. Lá na minha mensagem então. Lá no meu teste. Teste. Então a mensagem que eu vou esperar. Na verdade vai ser esse cara. Vamos lá. Vai ser essa mensagem aqui. Esse é um daqueles caras. Que a gente vê lá no nosso CreateVideoTeste.

**[17:23]** A gente acabou precisando. Pegar essa exception. Vou só confirmar aqui no CreateVideoTeste. Como que a gente fez essa parte. Eu acho que a gente pegou a exception aqui. Esse exception assertion. E aí depois. A gente vai ver a mensagem nesse exception assertion. A gente vai aproveitar aqui. Seguir a mesma linha. A gente está aqui no CreateVideoTeste. Beleza. Então aqui eu vou também pegar. Exception. Assertion. E uma vez que eu pego ele. Vou fazer exatamente o que a gente fez lá. Vou vir aqui e mandar esse cara. E aí exception assertion.

**[18:09]** Aí eu pego os erros daquela exception. Don't you list ali. Eu pego primeiro e vejo se a mensagem está batendo. Então a primeira mensagem. Realmente a da exception tem que bater com essa. E depois eu vou no erro especifico. Que vai ter só um. E verifico a mensagem. Vamos ver o que vai passar. Vou dar. Deu algum errinho. Vamos só confirmar o que é. Expected. To be expected validation error. Ah tá. Verdade. Expected exception. A gente colocou aqui nesse novo. Beleza. Vamos lá. Vamos ver se realmente vai validar ali. Belezinha. Passando aí.

**[18:57]** O nosso teste referente. Ao update ali do. Do vídeo. Nos casos de erro. Então fechou. Aí na próxima aula a gente parte. Para os próximos casos de teste. Para a gente verificar se está tudo redondinho. Muito obrigado por estar comigo em mais uma aula. E até a próxima. Valeu. Abraços.

---

← [Testando o NotFound no UpdateVideo](../m16-videos-use-cases/f336-m16-a76-testando-o-notfound-no-updatevideo.md) · [Testando o Update com relacionamentos de gêneros](../m16-videos-use-cases/f336-m16-a78-testando-o-update-com-relacionamentos-de-generos.md) →
