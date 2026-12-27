---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 17
titulo: "Montagem do contexto e prompt final"
duracao: "06:30"
status: transcrita
conteudo_id: 18437
video_id: "bf552a92-96a4-4c46-a4a1-b945495a64c3"
temas: []
---

# Montagem do contexto e prompt final

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Testando retrieval isolado](../m06-rag/fc11-m06-a16-testando-retrieval-isolado.md) · [Primeira resposta com RAG](../m06-rag/fc11-m06-a18-primeira-resposta-com-rag.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente testou o retrieval isolado. A gente fez uma pergunta, buscou os chunks do Postgres com o PgVector e olhou o que voltou. Antes de chamar o modelo, a gente acabou no final das contas fazendo isso. Perceba, a gente não chamou o modelo de A. Para não dizer que a gente não chamou, a gente utiliza um modelo de embedding para transformar a mensagem ali em um vetor. Agora, isso foi importante para a gente, porque agora a gente sabe separar uma coisa da outra. Uma coisa é encontrar candidatos de contexto, outra coisa é transformar esses candidatos em uma resposta final. E agora entra uma etapa muito importante e que muita gente trata como um detalhe, mas que na prática faz muita diferença, que é a montagem do contexto e o prompt final.

**[00:52]** Depois que o retrieval retorna os chunks, a aplicação ainda precisa decidir como esses trechos vão ser entregues para o modelo. E aqui mora um ponto muito importante. Montar um contexto não é simplesmente concatenar texto e jogar dentro do prompt. Se a gente faz isso de qualquer jeito, o modelo pode receber trechos fora de ordem, informações duplicadas, metadados perdidos, fontes sem identificação ou até contexto demais. E quando isso acontece, o problema não está mais na busca. O problema está em como a aplicação entregou evidência para o modelo. Então dá para pensar nessa etapa como uma camada de preparação. O retrieval encontrou as possíveis evidências ali para a gente.

**[01:38]** A montagem do contexto organiza essas evidências para que o modelo consiga usar isso melhor. Uma boa montagem de contexto normalmente precisa preservar algumas informações. O conteúdo do chunk, obviamente, claro, mas também o documento de origem, o título, a sessão, a versão e qualquer outro metadado importante para rastreabilidade. Porque no final, quando o modelo responder, a aplicação precisa saber de onde... Aquela resposta veio. Se eu mando para o modelo apenas o texto bruto, eu posso até conseguir uma resposta boa, mas eu perco parte da rastreabilidade. Já se eu mando o contexto de uma forma mais estruturada, com cada trecho identificado, fica mais fácil pedir para o modelo citar a fonte e também fica mais fácil em debugar tudo isso aí depois.

**[02:29]** Um outro cuidado é delimitar bem cada trecho. O modelo precisa entender onde começa e onde termina cada parte do contexto. Isso evita misturar informação. Por quê? Um trecho pode vir do documento de SLA, um outro trecho pode vir da política comercial, o outro do plano enterprise. Se tudo virar... um blocão de texto sem separação, a resposta pode misturar as regras de documentos diferentes. A gente também precisa pensar na ordem. Nem sempre a ordem retornada pela busca é a melhor ordem para a gente fazer o prompt. Às vezes faz sentido manter a ordem de relevância, às vezes faz sentido agrupar por documento, às vezes faz sentido colocar primeiro a fonte mais específica e depois uma fonte mais geral.

**[03:16]** O ponto é que a aplicação precisa ter uma estratégia, mesmo que simples. E tem também o limite de contexto. Só porque o Retrieval trouxe 5 ou 10 chunks, não significa que tudo precisa ir para o modelo. Cada chunk vira token. Isso aumenta o custo, aumenta a latência e pode atrapalhar na resposta. Então, a montagem do contexto também é uma camada de seleção. Ela decide, no final das contas, o que entra e o que vai ficar de fora. Além disso, o prompt final precisa ter instruções claras e ele precisa dizer para o modelo responder com base no contexto fornecido. Ele precisa dizer, também, para não inventar, quando a informação não estiver ali. Ele precisa dizer para a resposta, por exemplo, responder em português. E se for o padrão da aplicação, por exemplo, se a aplicação for em inglês, responda em inglês. Ou seja, a gente precisa orientar o formato da resposta.

**[04:12]** E obviamente que eu não estou nem falando ainda aqui, por exemplo, de segurança, de prompt injection ou qualquer coisa desse tipo. Eu estou falando aqui simplesmente em setar algumas boundaries, setar algumas... delimitações para fazer com que o modelo fique e responda somente dentro daquele contexto que a gente está trabalhando. Agora, um prompt final simples pode ter quatro partes. Primeiro, a instrução do sistema, dizer qual é o papel do assistente e quais regras ele deve seguir. Depois, o contexto recuperado, com os trechos organizados e identificados. Depois... a pergunta do usuário. E, por último, a orientação de saída. Por exemplo, responda de forma objetiva, use apenas esse contexto. Se não houver informação suficiente, diga que não encontrou informação e tudo mais.

**[05:05]** Isso é importante porque um prompt bom não é somente responder quando sabe. Um prompt bom, ele também sabe responder quando o contexto não sustenta a resposta. E essa talvez seja uma das diferenças mais importantes entre um protótipo e uma arquitetura mais confiável. No protótipo, a gente fica feliz quando o modelo responde. Numa aplicação real, a gente também precisa ficar feliz quando ela se recusa a responder corretamente. Por quê? Porque uma recusa... Correta é melhor do que uma resposta inventada com confiança. Então, nessa etapa, a aplicação começa a criar um contrato com o modelo. Ela diz, aqui estão os trechos que você pode usar, aqui está a pergunta, aqui está o formato esperado.

**[05:52]** E se a resposta não estiver nesses trechos, não invente. Claro que isso não é garantia absoluta. O modelo ainda pode errar. Mas essa estrutura reduz bastante o risco e melhora a previsibilidade do sistema. No próximo vídeo, a gente vai colocar isso na prática, a gente vai pegar alguns chunks retornados pelo retrieval, montar um contexto organizado. Criar um prompt final e gerar ali uma resposta com o reg. A partir daí, o nosso chat, ele deixa de ser apenas uma busca de chunks e começa a responder de verdade com base na nossa base de dados interna. Então vamos nessa.

---

← [Testando retrieval isolado](../m06-rag/fc11-m06-a16-testando-retrieval-isolado.md) · [Primeira resposta com RAG](../m06-rag/fc11-m06-a18-primeira-resposta-com-rag.md) →
