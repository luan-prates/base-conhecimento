---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Fluxos de Chamada"
aula: 2
titulo: "Quando uma chamada síncrona ainda faz sentido"
duracao: "04:17"
status: transcrita
conteudo_id: 18312
video_id: "01d7ab2a-43d0-4485-89f6-f11b8c2474dd"
temas: []
---

# Quando uma chamada síncrona ainda faz sentido

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Fluxos de Chamada](fc11-m04-fluxos-de-chamada.md)

← [O problema de execução em aplicações com IA](../m04-fluxos-de-chamada/fc11-m04-a01-o-problema-de-execucao-em-aplicacoes-com-ia.md) · [Streaming e latência percebida](../m04-fluxos-de-chamada/fc11-m04-a03-streaming-e-latencia-percebida.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior, a gente começou a falar sobre o problema de execução em aplicações com IA. A ideia principal era entender que uma chamada para IA, ela não entra sempre no software do mesmo jeito. Às vezes o usuário pode esperar a resposta na hora, às vezes faz sentido ele acompanhar a resposta, às vezes isso aí também faz sentido virar um job em background. Agora, a gente vai pelo caso mais simples, que é a chamada síncrona. E a chamada síncrona é basicamente o fluxo que a gente já está acostumada a fazer em aplicações web. O usuário faz uma ação, a aplicação recebe a requisição, o back-end chama a IA, espera a resposta completa e depois devolve alguma coisa para o usuário.

**[00:46]** Então imagina um endpoint bem simples, por exemplo, um POST para analisar um ticket de suporte. O usuário manda uma mensagem dizendo, fui cobrado duas vezes e preciso de ajuda com meu pagamento. A aplicação recebe essa mensagem, chama a IA e pede para ela devolver uma categoria, uma prioridade e um pequeno resumo daquele ticket. A resposta poderia ser alguma coisa como categoria billing, prioridade alta e um resumo dizendo que o cliente relata uma cobrança duplicada. Nesse caso, talvez faça sentido usar uma chamada assíncrona. Por quê? Porque a entrada é pequena, a saída também é pequena, a tarefa é bem objetiva e o usuário provavelmente espera uma resposta ali quase que imediata. Então, não tem muita coisa acontecendo aí.

**[01:34]** A IA não precisa analisar um documento gigante, não precisa gerar um relatório, ela não precisa processar centenas de registros. Ela só precisa olhar para um texto curto e devolver uma estrutura simples. Então, a chamada síncrona não é errada. O problema é quando a gente começa a usar a chamada síncrona para tudo. E isso é muito comum. Como que é o caminho, vamos dizer assim, mais simples de implementar? A gente tende a ter essa tendência de fazer toda a feature cunhar da forma como a gente sempre desenvolveu. Então esse é o grande ponto e a gente tem esse problema. Agora, uma coisa é esperar dois segundos para uma classificação curta. Outra coisa é esperar 20, 30, 40 segundos para gerar uma análise maior. A aplicação fica segurando a conexão, o usuário fica olhando para a tela sem saber o que está acontecendo e qualquer instabilidade...

**[02:32]** pode virar ali uma experiência mega ruim. E tem um outro ponto importante também. Quando a chamada é síncrona, normalmente a requisição inteira depende da resposta da IA. Então, se a IA demora, tudo vai demorar. Se a IA falha, a requisição vai falhar. Se estoura um timeout, o usuário pode achar que nada aconteceu e vai ter que clicar ali de novo. E a aplicação pode disparar a mesma tarefa mais de uma vez. Então, quando a gente fala de arquitetura com IA, a pergunta não é se a chamada síncrona é boa ou ruim. A pergunta é, essa tarefa é pequena o suficiente para justificar esse fluxo? Se for uma classificação curta, uma extração simples, uma validação rápida, talvez ali, beleza, faz sentido. Você chamar IA, vai esperar uma resposta e vai devolver um JSON.

**[03:21]** Agora, se a tarefa começar a ficar longa, se a resposta é muito grande, no final das contas, aí a gente já tem que utilizar outras estratégias. ou outras estratégias. Então, uma regra prática para você em relação a tudo isso. Pensar assim, se o usuário precisa da resposta agora para continuar usando aquela tela, e se essa resposta tende a voltar rápido, o síncrono vai funcionar muito bem. Mas se a resposta demora o suficiente para deixar o usuário inseguro, ou se existe um risco de timeout, ou se a tarefa envolve várias etapas, a gente tem que parar e pensar provavelmente em outro fluxo. E no próximo vídeo, a gente vai olhar para o streaming. Ele não elimina o tempo total da chamada, mas ele muda bastante a percepção do usuário. Beleza? Então, vamos nessa.

---

← [O problema de execução em aplicações com IA](../m04-fluxos-de-chamada/fc11-m04-a01-o-problema-de-execucao-em-aplicacoes-com-ia.md) · [Streaming e latência percebida](../m04-fluxos-de-chamada/fc11-m04-a03-streaming-e-latencia-percebida.md) →
