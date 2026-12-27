---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 9
titulo: "Colocando documento inteiro no prompt e entendendo o limite"
duracao: "05:13"
status: transcrita
conteudo_id: 18410
video_id: "02e5ba5a-275d-4295-ab07-63d77956f055"
temas: []
---

# Colocando documento inteiro no prompt e entendendo o limite

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Perguntando ao modelo sem RAG](../m06-rag/fc11-m06-a08-perguntando-ao-modelo-sem-rag.md) · [Arquitetura do RAG - ingestão, índice, retrieval e geração](../m06-rag/fc11-m06-a10-arquitetura-do-rag-ingestao-indice-retrieval-e.md) →

## Transcrição

**[00:00]** Bom, pessoal, e agora a gente vai dar mais um passo, tá? E é aqui que a coisa começa a ficar um pouco mais chata quando nós não temos RAG ou outros mecanismos para trabalho, tá? Então, o que acontece é o seguinte. Eu tenho agora aqui um arquivo que eu chamei de Context Chat. Se você olhar, eu tenho um prompt de instrução. E eu estou falando qual que é o meu documento principal, que é o Product Support SLA aqui para mim, buscando na minha pasta Knowledge Base, que basicamente é esse aqui, Product Support SLA. Então eu tenho esses documentos aqui, é um documento pequeno de forma geral, depois eu vou pedir para a IA gerar esse documento maior aqui para a gente. Mas o grande passo e o grande ponto aqui é que eu tenho as minhas instruções, que estão falando aqui para ele responder às perguntas, etc., e responder sempre em português.

**[00:56]** Aqui tem load document, ou seja, ele vai carregar o documento e aqui ele vai inicializar a aplicação que nem a gente já tinha feito. Por outro lado, o que acontece? Olha só, e aqui que é um ponto importante. No system message, eu tenho a minha instrução que eu passei, que são essas instruções, e depois eu pulo linha e tenho o documento e eu passo os dados do meu documento. Ou seja, eu coloco o nome aqui do meu documento. E aí, o que vai acontecer? Na hora que eu for conversar aqui e fazer as perguntas, nesse momento eu consigo fazer perguntas específicas sobre esse documento, que nesse caso é o de suporte, de SLA. E aí a gente começa a perguntar, que é algo óbvio, porque está no prompt, mas isso aí já vai nos ajudar. Então, eu vou colocar aqui um Python -m e aqui eu vou dar um context -chat aqui para a gente.

**[02:02]** E agora, ele falou, carreguei o documento Product Support SLA. E eu vou perguntar, qual é o SLA de vocês? E aqui ele coloca, olha só. O SLA de suporte do produto da FCAI Cloud, que é a nossa empresa fictícia, é definido de acordo com o plano contratado e a severidade do chamado. P1, P2 e P3. Plano Starter, Plano Pro e Plano Enterprise. Além disso, o Plano Enterprise, o SLA e etc. Mas, como funciona? Mas, quais são os planos? Vou colocar novamente aqui.

**[02:49]** Está vendo? Então aqui, o documento menciona três planos. Então, já dá para perceber que o documento menciona que é um prompt mal feito, porque a IA deveria colocar os planos são esses, não falar que o documento menciona. Mas se você perceber, a coisa aqui é a coisa mais boba do mundo, que é pegar as minhas instruções e embedar junto, embedar não de banco de dados, mas colocar o conteúdo inteiro do documento aqui dentro. E, novamente, é um ponto importante para você saber. Muitas vezes, Fazer isso dá certo e funciona e é recomendável. São documentos longos de contexto que vão ajudar. E daí você pode perguntar, Wesley, mas toda hora que chamar vai gastar token? Depende, você pode colocar isso num cache.

**[03:37]** E aí você vai ter um desconto gigantesco na hora de chamar o provider e coisas desse tipo. Então não é porque o seu prompt inicial é grande que necessariamente ele vai ser mais caro, principalmente se você souber utilizar o cache do provider. Agora, o grande ponto de tudo isso é manter esse documento atualizado e quando esse documento começa a ficar muito grande, aí sim... A gente começa a ter esses problemas de cache, a gente tem problemas de atualização, e aí a gente começa a entrar num lugar que começa a ficar cada vez mais inviável, você pegar um prompt gigante e colocar ali para a IA navegar e ler. Vamos imaginar que eu quisesse fazer uma pergunta sobre, sei lá, a Bíblia. Imagina eu pegar a Bíblia inteira e colocar num prompt. Não dá para fazer isso. Vai estourar a janela de contexto, a gente vai ter todos os problemas do mundo.

**[04:24]** E fora que às vezes a pessoa vai querer saber uma coisinha e para isso ela tem que ler tudo, então não faz sentido muitas vezes, mas quando às vezes eu tenho um, dois documentos mesmo que eles sejam um pouco grandes e não vai mudar muito dependendo da situação, é mais fácil trabalhar dessa forma, do que necessariamente fazer um reg, etc, com um monte de banco de dados, então você tem que pensar muito bem, porque nem sempre a melhor solução é reg, às vezes fazer isso que a gente acabou de fazer, funciona tranquilamente. Fechou? Então, somente para a gente seguir passo a passo o que a gente acabou de fazer, a gente simplesmente colocou no contexto da IA as nossas informações, além da informação que ela já é treinada. Então, agora ela consegue responder de forma contextual para a gente.

---

← [Perguntando ao modelo sem RAG](../m06-rag/fc11-m06-a08-perguntando-ao-modelo-sem-rag.md) · [Arquitetura do RAG - ingestão, índice, retrieval e geração](../m06-rag/fc11-m06-a10-arquitetura-do-rag-ingestao-indice-retrieval-e.md) →
