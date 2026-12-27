---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Fluxos de Chamada"
aula: 3
titulo: "Streaming e latência percebida"
duracao: "05:31"
status: transcrita
conteudo_id: 18313
video_id: "2716a9fa-8d05-4787-91c0-bb4d735ff099"
temas: []
---

# Streaming e latência percebida

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Fluxos de Chamada](fc11-m04-fluxos-de-chamada.md)

← [Quando uma chamada síncrona ainda faz sentido](../m04-fluxos-de-chamada/fc11-m04-a02-quando-uma-chamada-sincrona-ainda-faz-sentido.md) · [Quando transformar IA em processamento assíncrono](../m04-fluxos-de-chamada/fc11-m04-a04-quando-transformar-ia-em-processamento-assincrono.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente falou sobre chamadas síncronas. A ideia era entender que elas ainda fazem sentido quando a tarefa é pequena, objetiva, e a resposta precisa ali voltar na hora. Mas também a gente viu que, conforme a resposta começa a ficar mais longa, ou a experiência começa a ficar mais travada, talvez esse fluxo não seja o melhor caminho. Agora a gente entra em um segundo formato que é o streaming. Quando a gente fala em streaming com a IA, Muita gente associa imediatamente com o chat. E realmente o chat é um exemplo bem comum. Mas o grande ponto aqui, no final das contas do chat, é que você faz uma pergunta, o modelo começa a responder aos poucos e o texto vai aparecendo na tela.

**[00:46]** Só que, arquiteturalmente, o ponto mais importante não é o chat nesse caso em si. O ponto é que a aplicação não precisa esperar a resposta completa, para começar a entregar alguma coisa para o usuário. Isso muda bastante a percepção. Imagine que a IA vai gerar uma explicação sobre um ticket de suporte. Se a aplicação esperar a IA terminar tudo, o usuário fica parado olhando para uma tela carregando. Agora, se a resposta começa com algo, analisando o problema e logo depois já aparece o ticket parece estar relacionado com a cobrança, a sensação muda. O usuário entende que alguma coisa já está acontecendo. E aqui tem um detalhe importante. Streaming não significa necessariamente que o processamento total ficou menor.

**[01:36]** Muitas vezes o tempo total pode ser praticamente o mesmo. O que muda é o tempo até o usuário ver a primeira parte da resposta. E esse é um conceito importante quando a gente fala em experiência com IA. Uma coisa é o tempo total para terminar tudo, retorno visível. Em várias features com IA, esse primeiro retorno, ele já reduz bastante a sensação de espera. Então, no nosso exemplo de tickets, a gente poderia ter um endpoint como um POST, sei lá, /tickets, /explain. A aplicação recebe a mensagem do usuário, chama IA com o streaming e começa a devolver pedaços da explicação conforme eles vão sendo gerados. Na prática, isso funciona muito bem. Quando a saída é texto, é uma explicação, ou, por exemplo, tem uma recomendação, um resumo, ou qualquer tipo de análise que faz sentido ser consumida ali progressivamente.

**[02:40]** O usuário não precisa esperar a frase final para começar a entender o caminho da resposta. Mas o streaming também não serve para tudo. Se a sua aplicação receber, sei lá, um JSON final... E para validar aquele JSON e só depois poder tomar uma decisão importante, talvez o streaming não vá ajudar tanto. Por exemplo, se a IA precisa devolver uma estrutura com categoria, prioridade, riscos, campos obrigatórios, pode ser que você precise esperar a resposta completa antes de confiar naquele resultado. Nesse caso, mostrar os pedaços no meio do caminho pode até atrapalhar, afinal, um JSON parcial não tem muito valor para o usuário final. E pior, Ele pode dar até a impressão que a aplicação já tem uma resposta confiável, quando, na verdade, ainda a gente está, vamos dizer assim, montando algo que precisa ser validado.

**[03:35]** Então, a decisão aqui não é simplesmente streaming é melhor. A decisão é, essa resposta pode ser útil enquanto ela está sendo construída? Se a resposta for uma explicação, normalmente sim. Se for uma conversa, normalmente sim. Se for um relatório textual, o usuário pode acompanhar? Talvez sim. Agora, se for uma decisão estruturada, que precisa ser validada, principalmente antes, talvez não. Um outro ponto é que streaming muda um pouco a responsabilidade do back-end e do front-end. O back-end precisa conseguir enviar a resposta em partes. O front-end precisa exibir essas partes de forma clara. E a aplicação precisa lidar... com falhas no meio do caminho, porque pode acontecer de a resposta começar e depois quebrar.

**[04:25]** Então, o streaming melhora a percepção, mas também exige um cuidado no desenho do fluxo. A pergunta prática para esse tipo de decisão é simples. O usuário ganha alguma coisa vendo a resposta aos poucos? Se sim, o streaming pode melhorar bastante a experiência. Se não, talvez seja melhor continuar com uma resposta completa ou... a partir de um outro formato. E é justamente esse outro formato que a gente vai ver, porque tem casos que nem síncrono e nem streaming acabam resolvendo bem. Aí a chamada começa a aparecer muito mais num formato de um job, algo assíncrono, para que a resposta, de forma geral, ela não vai ser imediata e o usuário... vai ter que esperar de alguma outra forma, utilizando alguma outra estratégia. Isso já acontece bastante nos dias de hoje, mas é uma outra situação que a gente tem que agora trabalhar com IA.

**[05:17]** A IA também entra nesse tipo de categorização, vamos dizer assim, nesse tipo de problema. Esse problema começa a aparecer. Beleza? Então, vamos nessa.

---

← [Quando uma chamada síncrona ainda faz sentido](../m04-fluxos-de-chamada/fc11-m04-a02-quando-uma-chamada-sincrona-ainda-faz-sentido.md) · [Quando transformar IA em processamento assíncrono](../m04-fluxos-de-chamada/fc11-m04-a04-quando-transformar-ia-em-processamento-assincrono.md) →
