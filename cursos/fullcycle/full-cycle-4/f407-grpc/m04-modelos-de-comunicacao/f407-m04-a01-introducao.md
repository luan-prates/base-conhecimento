---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Modelos de comunicação"
aula: 1
titulo: "Introdução"
duracao: "03:16"
status: transcrita
conteudo_id: 15705
video_id: "3d46d9ec-283d-4ed8-a718-f6491f8465fd"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Modelos de comunicação](f407-m04-modelos-de-comunicacao.md)

← [Cuidados ao atualizar o arquivo proto](../m03-protocol-buffer/f407-m03-a08-cuidados-ao-atualizar-o-arquivo-proto.md) · [Implementado método Unary](../m04-modelos-de-comunicacao/f407-m04-a02-implementado-metodo-unary.md) →

## Transcrição

**[00:00]** Bom pessoal, agora chegou a hora de nós falarmos sobre os modelos de comunicação suportados pelo gRPC, começando aqui pelo mais simples deles, que é o modelo unário ou unary, onde o client vai enviar uma única mensagem ao servidor, e o servidor vai responder também como única mensagem e vai finalizar a chamada. Esse daqui é o modelo mais simples e é o modelo que nós utilizamos no decorrer da sessão anterior. Então à medida que nós íamos desenvolvendo aquele exemplo para entender como o protocol buffer funciona nós utilizávamos o postman como client, nós sempre enviávamos uma única mensagem e o servidor sempre nos respondia com uma única resposta e finalizava ali a chamada. Agora, nós podemos utilizar também o server streaming então caso você se recorde das primeiras aulas, eu disse que uma das vantagens de se utilizar o GRPC é justamente o suporte a streaming.

**[00:48]** E nós temos aqui o server streaming, que é quando nós enviamos uma única mensagem ao servidor, e o servidor processa aquela mensagem, porém nos devolve várias mensagens no decorrer do tempo. Então, ao invés de ele nos retornar simplesmente uma mensagem e finalizar a chamada, ele mantém a chamada aberta e vai nos retornando várias mensagens através do tempo. Nós temos também aqui client e stream, que é o contrário, então agora nós temos ali o nosso client enviando várias mensagens, e depois que o server processa todas essas mensagens, o client para de mandar essas mensagens, então o server retorna uma única resposta. Por fim, nós temos o streaming bidirecional, que é quando o streaming acontece dos dois lados. Então nós temos o cliente enviando várias mensagens e o servidor respondendo também com várias mensagens.

**[01:34]** E não existe uma ordem específica. Nós podemos ali ter o server retornando as mensagens depois que o cliente envia todas as mensagens de request, ou então nós podemos ter o client enviando uma mensagem e o server já processando e retornando a resposta para aquela mensagem. Então não há uma ordem específica, essa comunicação acontece ali em qualquer ordem. E para exemplificar esses modelos de comunicação, nós iremos criar um serviço bem simples e receberá o código de uma ação, uma ação da bolsa de valores, e vai retornar o preço dessa ação. Nós não faremos nada muito complexo, nós não vamos consumir uma API externa, por exemplo, para obter o preço real, mas nós vamos simplesmente gerar um valor aleatório e utilizar esse valor como sendo o preço. Mas nós vamos evoluir essa aplicação para aplicar esses modelos de comunicação.

**[02:25]** Então nós veremos como transformar essa aplicação simples em uma aplicação que utiliza server streaming, depois nós vamos criar também o nosso client e nós vamos aplicar o client streaming e também iremos aplicar o streaming bidirecional, certo? Para o lado do servidor nós utilizaremos o C Sharp, na verdade eu vou utilizar o C Sharp mas você pode trabalhar com a linguagem que você preferir. Inclusive, eu recomendo que você utilize a linguagem com a qual você trabalha no seu dia a dia. Para o lado do client, eu utilizarei o JavaScript, mas, novamente, você pode utilizar qualquer outra linguagem. A ideia aqui é nós não ficarmos presos a uma única linguagem, e é por isso também que eu resolvi utilizar várias linguagens para nós termos exemplos aí diversos e mostrar também a flexibilidade do gRPC, certo?

**[03:12]** Então eu espero que você esteja animado, vejo você na nossa próxima aula.

---

← [Cuidados ao atualizar o arquivo proto](../m03-protocol-buffer/f407-m03-a08-cuidados-ao-atualizar-o-arquivo-proto.md) · [Implementado método Unary](../m04-modelos-de-comunicacao/f407-m04-a02-implementado-metodo-unary.md) →
