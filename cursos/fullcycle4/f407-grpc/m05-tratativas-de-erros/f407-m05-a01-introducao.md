---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Tratativas de erros"
aula: 1
titulo: "Introdução"
duracao: "03:22"
status: transcrita
conteudo_id: 15715
video_id: "0f6d0840-7f96-44cf-8416-d48cf2779222"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Tratativas de erros](f407-m05-tratativas-de-erros.md)

← [Bidirectional Streaming - Parte 2](../m04-modelos-de-comunicacao/f407-m04-a10-bidirectional-streaming-parte-2.md) · [Standard Error Model vs Rich Error Model](../m05-tratativas-de-erros/f407-m05-a02-standard-error-model-vs-rich-error-model.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais um módulo aqui do nosso curso. E nesse módulo nós falaremos sobre tratativa de erros. No módulo anterior, nós exploramos as diferentes formas de comunicação ou os diferentes modelos de comunicação suportados pelo gRPC, porém nós focamos mais no caminho feliz. Nós não fizemos nenhuma validação de mensagem ou nada do tipo. Porém, nós vimos ali alguns cenários de erro. Vamos considerar aqui como exemplo o último método que nós desenvolvemos que é o GetStockPrice com streaming bidirecional nós vimos aqui que nós podemos invocar este método enviar várias mensagens podemos inclusive enviar aqui a mesma ação diversas vezes ou enviar uma ação diferente e quando nós não tivermos mais nenhuma ação nós podemos finalizar o streaming e nós recebemos aqui um status de sucesso, status 0 que significa ok, ou seja o server processou todas as mensagens e não teve nenhum problema porém nós vimos, caso você não se recorde que nós podemos também cancelar uma requisição, então nós podemos aqui invocar o nosso método enviar algumas mensagens mas antes de finalizar o streaming ou antes de o server processar todas as mensagens, nós cancelamos aqui a nossa chamada e nós recebemos aqui o status 1, que significa chamada cancelada. Geralmente esse cancelamento acontece por parte do client, porém nós podemos também cancelar por parte do servidor, como nós fizemos aqui.

**[01:29]** Então nós fazemos um check de deadline, nós verificamos se o deadline está muito próximo e caso ele esteja muito próximo, de forma que a gente não consiga fazer a tratativa daquela mensagem, processar aquela mensagem, nós podemos já cancelar de forma imediata e é o que nós fizemos aqui para o server streaming, onde nós retornamos também o status 1 de cancelamento. Além disso, nós vimos também como setar aqui o deadline, então se eu colocar, por exemplo, um deadline de 3 segundos, ou seja, 3 mil milissegundos e iniciarmos a nossa call, enviarmos uma mensagem, mas não finalizarmos o nosso streaming, após 3 segundos nós receberemos aqui um status 4, que significa deadline exceeded. Então esses daqui foram os 3 status que nós conhecemos até agora, que nós vimos nos nossos exemplos, o status 0, o status 1 e o status 4. Porém existem muitos outros status e é importante que a nossa aplicação faça as validações necessárias, faça a tratativa de erros corretamente e então retorne o status adequado, assim como nós fazemos quando nós trabalhamos com APIs REST. E o interessante é que nós podemos fazer uma correlação entre os status code HTTP e os status code aqui do gRPC.

**[02:51]** É importante para que a gente consiga entender, já que nós trabalhamos mais com as nossas APIs REST, estamos começando a trabalhar com gRPC agora, então esse relacionamento nos ajuda. Nem sempre é um relacionamento um para um, mas essa correlação pode nos ajudar a associar melhor e fazer a tratativa de erros correta, beleza? Nós veremos mais detalhes, falaremos sobre todos esses status codes possíveis na próxima aula, vejo você lá!

---

← [Bidirectional Streaming - Parte 2](../m04-modelos-de-comunicacao/f407-m04-a10-bidirectional-streaming-parte-2.md) · [Standard Error Model vs Rich Error Model](../m05-tratativas-de-erros/f407-m05-a02-standard-error-model-vs-rich-error-model.md) →
