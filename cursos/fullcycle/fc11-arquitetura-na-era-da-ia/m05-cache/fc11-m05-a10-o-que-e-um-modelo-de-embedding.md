---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 10
titulo: "O que é um modelo de embedding"
duracao: "05:25"
status: transcrita
conteudo_id: 18345
video_id: "55553325-78b3-48de-8e3f-05e207fff766"
temas: []
---

# O que é um modelo de embedding

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Cache com fingerprint](../m05-cache/fc11-m05-a09-cache-com-fingerprint.md) · [Gerando embeddings de textos](../m05-cache/fc11-m05-a11-gerando-embeddings-de-textos.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente evoluiu o cache para usar fingerprint, ou seja, a chave deixou de depender só da mensagem do usuário e passou a considerar também a versão do prompt, versão das regras e da capacidade do modelo. Agora a gente vai começar uma nova parte do nosso capítulo, porque até aqui o nosso cache ainda depende de uma ideia simples. Mensagem precisa ser igual depois de normalizada para a gente reutilizar a nossa resposta. Só que em aplicações com IA, muitas vezes o texto muda, mas a intenção é praticamente a mesma. Por exemplo, uma pessoa pode escrever, como eu cancelo minha assinatura? A outra pode escrever, quero cancelar meu plano. Outra pode mandar, onde eu paro a minha cobrança?

**[00:46]** Os textos são diferentes. Se eu fizer um cache exato, olhando só para o texto normalizado, cada uma dessas mensagens vai gerar uma chave diferente. Então a aplicação vai chamar a IA. De novo, em todos os casos. Só que, semanticamente, talvez todas estejam falando de uma única intenção ou uma intenção parecida. E é aqui que começa a entrar o conceito de embedding. Um modelo de embedding não é um modelo de chat. Essa é a primeira coisa que precisa ficar clara. Ele foi feito para conversar, responder perguntas, gerar textos ou explicar alguma coisa para o usuário. Ele recebe um texto e devolve uma representação numérica desse texto.

**[01:33]** Ou seja, na prática, ele transforma uma frase em um vetor, um array de números gigante. Esse vetor não é algo que a gente olha e interpreta manualmente. Não faz sentido olhar para o número a número e tentar descobrir o que cada posição significa. O valor dele está no fato de que textos com sentidos próximos tendem a gerar vetores mais próximos. Textos com sentidos mais distantes tendem a gerar vetores mais distantes. Então, em vez de eu comparar duas strings, a gente começa a comparar duas representações semânticas. Essa é uma mudança muito importante. Quando eu comparo texto puro, a pergunta é, essas duas frases são iguais? Quando eu comparo embeddings, a pergunta muda para...

**[02:26]** Essas duas frases estão próximas em significado e isso abre um espaço para o cache semântico. No cache exato, eu só consigo reaproveitar uma resposta quando a entrada é igual. No cache semântico, eu tento descobrir se já existe uma resposta anterior para algo parecido o suficiente. Se existir, talvez eu consiga reutilizar aquela resposta sem chamar a IA de novo. Mas aqui tem um cuidado grande. Parecido. não quer dizer igual. Similaridade não quer dizer equivalência. Duas mensagens podem ser próximas no embedding e mesmo assim não deveriam reaproveitar a mesma resposta. Por exemplo, quero cancelar a minha assinatura e quero cancelar uma reunião.

**[03:14]** Elas podem ter palavras parecidas, mas são problemas completamente diferentes. Ou então, uma mensagem pode parecer parecida com a outra, mas... Tem um detalhe que muda ali a decisão. Por isso o embedding não decide sozinho. Ele ajuda a encontrar candidatos. A aplicação ainda precisa ter política. Ela precisa ter um threshold. Ela precisa validar a versão do prompt, a versão da regra, da capacidade no modelo. E dependendo do sistema, outros contextos também. O embedding ajuda a dizer, olha, isso aqui parece próximo. Mas a aplicação ainda precisa decidir se é seguro reutilizar. No capítulo, nesse nosso capítulo, a gente vai utilizar embeddings de uma forma bem específica.

**[04:02]** A gente não está nem entrando em regex ainda. Essa distinção, inclusive, é bem importante. No regex, a gente vai falar sobre isso. Eu uso embeddings para buscar trechos de documentos. ou conhecimento externo para montar um contexto e chamar IA para gerar uma nova resposta. Aqui no cache semântico, a pergunta é outra. Eu quero saber se eu já respondi algo parecido antes e se eu posso reaproveitar aquela resposta. Então, a tecnologia começa a ser parecida, mas a intenção arquitetural é completamente diferente. Nesse momento, guarda isso. O modelo de embedding transforma texto em vetor para permitir comparação por proximidade de significado. Ele não gera a resposta final.

**[04:48]** Ele cria uma representação que a aplicação pode usar para buscar, para comparar, para gerar decisão em todos esses aspectos. Então, na próxima aula, a gente vai gerar embeddings de algumas mensagens para ver isso acontecendo no código. Ainda não vamos integrar tudo isso com um cache semântico. Primeiro, a gente vai entender a chamada de modelo de embedding, ver o retorno, ver a dimensão do vetor e separar bem isso de modelos ali que a gente está acostumado a trabalhar em modelos de chat, por exemplo. Ok? Então, vamos nessa.

---

← [Cache com fingerprint](../m05-cache/fc11-m05-a09-cache-com-fingerprint.md) · [Gerando embeddings de textos](../m05-cache/fc11-m05-a11-gerando-embeddings-de-textos.md) →
