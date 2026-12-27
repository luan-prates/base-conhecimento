---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 2
titulo: "Cache em aplicações com IA não é só performance"
duracao: "07:17"
status: transcrita
conteudo_id: 18336
video_id: "2ff0745e-3528-4de0-91bf-fa45d939eb68"
temas: []
---

# Cache em aplicações com IA não é só performance

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Código-fonte](../m05-cache/fc11-m05-a01-codigo-fonte.md) · [Hit, miss e cache-aside](../m05-cache/fc11-m05-a03-hit-miss-e-cache-aside.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? Agora a gente vai entrar em um assunto que parece ser muito conhecido para qualquer pessoa que já trabalha com desenvolvimento há algum tempo, que é o cache. Só que aqui tem um ponto importante. A gente não vai tratar cache simplesmente como aquela técnica clássica para deixar uma aplicação mais rápida. Isso todo mundo já sabe, ou pelo menos conceitualmente conhece. A ideia aqui é entender o que muda... quando a gente começa a colocar inteligência artificial no meio da aplicação. Porque em aplicações tradicionais, muitas vezes o cache aparece para evitar uma consulta no banco, evita uma chamada para uma API externa, ele reduz a carga para algum serviço ou até melhora um tempo de resposta de uma tela.

**[00:50]** Isso continua existindo, só que quando a gente fala de IA, o cache começa a ganhar uma importância diferente. Porque cada chamada para o modelo pode envolver latência, custo, limite de uso, instabilidade, variação de resposta e, dependendo do caso, até o risco de retornar algo que não deveria ser mais reutilizado. Então o problema deixa de ser apenas, como que eu deixo isso mais rápido? E a pergunta passa a ser, essa chamada para IA realmente precisa acontecer de novo? Essa mudança de pergunta é muito importante. Vamos imaginar uma feature simples que analisa os nossos tickets de suporte. O usuário manda uma mensagem dizendo que está com dúvida sobre cobrança.

**[01:37]** A aplicação chama o modelo, o modelo classifica aquilo ali como billing, retorna uma confiança ali sobre isso, talvez até uma explicação curta, e o sistema segue o fluxo. E até aqui, tudo bem. Mas se uma mensagem muito parecida entrar de novo, com a mesma versão do prompt, com as mesmas regras de classificação, com o mesmo tipo de análise, será que faz sentido eu pagar outra chamada para o modelo? Será que faz sentido eu esperar de novo ali pela inferência? Será que faz sentido eu consumir novamente token, rede, provider, timeout, ter retry, tudo isso para chegar em uma resposta que provavelmente a gente já tem? Então, essa é a nossa primeira camada do raciocínio.

**[02:23]** Cache em aplicações com IA, em parte, ela é uma estratégia de performance, mas ela também é uma estratégia de custo e também é uma estratégia de resiliência. Se eu consigo evitar chamadas desnecessárias ao modelo, eu reduzo latência, reduzo custo, reduzo pressão em cima do provider e diminuo a chance de uma instabilidade externa afetar a experiência do usuário. Só que tem um outro lado. O cache também pode virar uma fonte de erro. E é aqui que muita gente acaba simplificando demais. Não basta eu pegar uma pergunta do usuário, jogar numa chave e pronto. Porque a IA, vamos dizer assim, a resposta não depende só da pergunta. Ela depende do prompt utilizado, da versão das regras, do modelo escolhido, dos parâmetros, do contexto disponível naquele momento e o tipo de resposta que a aplicação espera.

**[03:20]** Por exemplo, se eu tenho uma pergunta, Quero cancelar a minha assinatura. Talvez, em um cenário simples, a resposta seja uma. Mas se as regras de cancelamento mudaram ontem, o cache de ontem pode já não servir mais. Se o prompt foi ajustado para classificar melhor os casos de cobrança, o cache antigo pode estar tecnicamente válido com o dado armazenado. Mas ele é inválido como decisão atual da aplicação. Então, quando a gente fala de cache nesse tipo de sistema, a gente precisa pensar em identidade de contexto. A resposta cacheada não é só uma resposta, ela é uma resposta produzida em cima de uma versão específica de um prompt, de regra, de modelo e de interpretação.

**[04:09]** E esse é o motivo pelo qual o cache com IA pode ser muito mais arquitetural do que parece. Não é só colocar no Redis no meio, não é só salvar um JSON numa tabela, não é só criar ali um TTL de 5 minutos e achar que o problema está resolvido. Essas coisas podem fazer parte da solução, claro, mas a decisão importante vem antes. O que exatamente eu estou reutilizando? Em quais condições isso continua correto? Quando que eu devo invalidar? Quando eu aceito uma resposta antiga? Quando eu prefiro chamar novamente o modelo? E perceba que isso conversa diretamente com o que a gente viu antes, porque primeiro a gente falou de gateway, proxy, fallback, timeout, e de uma forma de a gente controlar mais a aplicação para chamar a IA.

**[04:59]** Depois a gente falou como que a aplicação consegue se comportar enquanto ela espera uma resposta de uma forma assíncrona com streaming ou com jobs. E agora a gente dá mais um passo que ao em vez de pensar apenas de como esperar melhor, a gente vai pensar em quando não precisamos esperar porque talvez aquela chamada possa ser evitada. Só que essa decisão precisa ser feita com muito cuidado. Em alguns casos, o cache... vamos dizer assim, o cache exato, ele vai resolver. A mesma entrada, com o mesmo fingerprint, pode devolver a mesma resposta. Mas, em outros casos, a entrada não é exatamente igual, mas ela tem a mesma intenção. E aí começa a aparecer a ideia de cache semântico, que mais para frente a gente vai implementar utilizando embeddings, pgVector, mas antes da gente chegar lá, a gente precisa organizar a base, que é Hit, miss, TTL, invalidação, fingerprint, versão de prompt e política de cache.

**[06:05]** A ideia desse capítulo é a gente construir esse raciocínio aos poucos. A gente vai começar pelo caso mais simples, uma aplicação que chama IA toda vez. Depois a gente vai colocar um cache exato. Depois a gente vai melhorar a chave de cache com fingerprint. Depois a gente vai entender o embedding, para entender como comparar o significado e não só aquele texto igual. E mais para frente, nós vamos falar ali do cache, como que ele acontece no próprio provedor, porque a OpenAI, o Gemini, a Anthrop, ele tem formas diferentes de reaproveitar partes do prompt. Então, o ponto principal dessa primeira aula aqui é esse. Cache em aplicação com IA não é apenas uma otimização. É uma decisão de arquitetura sobre reutilização.

**[06:54]** Quando bem aplicado, ele reduz custo, latência, dependência externa. Quando mal aplicado, ele pode devolver uma resposta velha, fora de contexto ou simplesmente errada. Então, a partir daqui, a gente vai montar essa base com calma e depois a gente vai evoluir o projeto prático para a gente ver tudo isso funcionando no código.

---

← [Código-fonte](../m05-cache/fc11-m05-a01-codigo-fonte.md) · [Hit, miss e cache-aside](../m05-cache/fc11-m05-a03-hit-miss-e-cache-aside.md) →
