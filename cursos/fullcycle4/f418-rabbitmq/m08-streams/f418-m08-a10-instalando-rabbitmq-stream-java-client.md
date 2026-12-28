---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 10
titulo: "Instalando RabbitMQ Stream Java Client"
duracao: "04:48"
status: transcrita
conteudo_id: 16104
video_id: "6bbbfab8-8391-4181-abd7-3d95e33db4bf"
temas: []
---

# Instalando RabbitMQ Stream Java Client

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Declaração do Stream](../m08-streams/f418-m08-a09-declaracao-do-stream.md) · [Publicando mensagens](../m08-streams/f418-m08-a11-publicando-mensagens.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos fazer a instalação da biblioteca do Java Client mantida lá pela equipe do ReptMQ, aquela que nós já vimos anteriormente, que é essa biblioteca, na verdade não, aqui a documentação, mas a biblioteca em si. Então nós vamos chegar naquele build Gradle que nós já mexemos aqui, independence, aqui, independência, debaixo aqui desse libs.guava, vou colocar implementation, passando com .ruptmq, dois pontos, string client, que é assim que é o nome oficial registrado na árvore do Gradle e a versão dele. O Java tem muito essa maneira de ter um domínio invertido, aqui como se fosse um namespace, e aí desse com o .reptime que eu posso pegar outras lib também existentes.

**[00:58]** Ok. Então nós podemos fazer aqui o ponto eu tenho que entrar na verdade na pasta Então nós podemos fazer aqui o ponto... Eu tenho que entrar na verdade na pasta... source 18 streams... Aí eu tenho ali o Gradle W... Posso fazer um run. Na hora que ele ver que tem algo novo ali que ele vai comparar com o que ele tem instalado, então ele vai puxar essa biblioteca para que a gente possa utilizar. Pronto. Podemos usar qualquer classe como referência, eu quero ver se eu consigo fazer o import do comwebgmq.stream e aí nós vamos ter aqui uma lista de classes, é assim que a gente vai.

**[01:44]** Eu posso importar uma classe por linha ou importar todas do pacote dessa forma. Mas aí ele vai ficar avisando aqui que ele não consegue resolver, isso aqui é um erro do ReptMQ. Ele mostra esse javareddy aqui embaixo, é que ele deveria fazer a indexação dele e a medida que a gente faz essas instalações ele funciona funciona, mas também eu tenho a versão Insider aqui do VS Code, então as extensões às vezes podem ter algum problema. Então aqui eu posso simplesmente fechar o VS Code e abrir de novo se eu quiser, ou até fazer o rebuild container de forma mais regressiva, na verdade isso aqui nem é recomendado porque pode demorar um pouquinho. Quando ele faz o rebuild ele levanta tudo, mas como não tem nenhuma modificação nos arquivos de doc, ele vai abrir aqui mais rapidamente. Ele já está subindo os containers.

**[02:44]** Eu já tive aqui o start e pronto. Eu só quero verificar se o meu cluster está totalmente de pé aqui. Ótimo. E se o meu cluster está constando... É bom sempre verificar se ele subiu não os nós separados, mas um cluster com três nós. Então, ótimo. Isso está funcionando. parados, mas um cluster com três nós. Então ótimo, isso está funcionando. Então agora, na hora que ele vai fazer aqui a ativação dele, faz a indexação. Isso aqui é uma forma de forçar. Ele vai mostrar aqui para a gente algumas informações já. Vamos aguardar ele terminar de fazer esse processo aqui. Aqui ele fica fazendo várias verificações, dá para poder ter o log disso. Ele está fazendo o download, já está vendo?

**[03:32]** De várias coisas, pronto. Então, agora nós devemos ter acesso aqui a AutoComplete já, ou não? Ele ainda está baixando. Enquanto ele estiver aqui embaixo no rodapé baixando, nem precisa mexer. Eu acredito que a minha extensão Java também, pode ser que ela esteja desativada. Não está ativada. Ótimo. Então, pronto. Agora sim. Então nós temos aqui todas essas classes, questões de consumo, a gente já vê que deu certo. Então isso aqui nos dá uma experiência muito melhor, porque você pode digitar aqui produtor, eu tenho um tipo de produtor, por exemplo, e já posso fazer o código IA já estar digitando ali o que eu deveria fazer. Então, esse aqui é o próximo passo.

**[04:27]** Se você estiver usando uma ideia estável, dificilmente isso tende a acontecer. Tem uma opção, se eu não me engano, aqui de Clear. Essa opção também é que ela costuma funcionar para ele fazer a indexação. Mas agora já estamos preparados para poder fazer os nossos produtores e consumidores.

---

← [Declaração do Stream](../m08-streams/f418-m08-a09-declaracao-do-stream.md) · [Publicando mensagens](../m08-streams/f418-m08-a11-publicando-mensagens.md) →
