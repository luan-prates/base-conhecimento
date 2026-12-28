---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 22
titulo: "Cache da aplicação não é cache do provider"
duracao: "06:11"
status: transcrita
conteudo_id: 18357
video_id: "4a59d594-8ae5-4178-aa8f-16dc35a785ae"
temas: []
---

# Cache da aplicação não é cache do provider

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Camadas de cache em aplicações com IA](../m05-cache/fc11-m05-a21-camadas-de-cache-em-aplicacoes-com-ia.md) · [Como OpenAI, Anthropic e Gemini tratam prompt caching](../m05-cache/fc11-m05-a23-como-openai-anthropic-e-gemini-tratam-prompt.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente organizou as camadas onde o cache pode aparecer em uma aplicação com IA. A gente falou do cache dentro da aplicação, do cache em uma camada de gateway ou um proxy e também do cache que pode acontecer no próprio provider. Agora eu quero separar melhor uma confusão comum. Cache da aplicação e cache do provider não resolvem o mesmo problema. Essa diferença é importante porque se a gente misturar as duas coisas, a arquitetura começa a ficar confusa. Você pode achar que está economizando chamadas para IA, quando na verdade só está reduzindo parte do custo daquela chamada. Ou pode achar que o provider está protegendo sua regra de negócio, quando na realidade ele não sabe nada sobre o significado daquela resposta dentro da sua aplicação.

**[00:49]** Então vamos começar pelo cache da aplicação. Quando a nossa aplicação retorna uma resposta do cache exato ou do cache semântico, o modelo de chat não é chamado. O fluxo para antes disso aí. A aplicação olha para o que já tem, decide que aquilo pode ser reaproveitado e devolve ali a resposta. Nesse caso, o cache é uma decisão do sistema. Foi isso que a gente implementou no nosso analisador de tickets. Se a mesma mensagem chega com o mesmo fingerprint... vem do cache exato, se a mensagem diferente chega, mas ela é parecida o suficiente com uma resposta anterior, dentro do mesmo fingerprint, e é acima do threshold, ela pode vir do cache semântico. Nos dois casos, a aplicação está dizendo, eu já tenho uma resposta válida para isso. Agora, o cache do provider, ele tem uma outra natureza.

**[01:41]** No cache do provider, normalmente, a chamada ainda acontece. A aplicação ainda envia... uma requisição para OpenAI, para o Gemini, para o Anthropic ou outro provider. O que acontece é que o provider reconhece uma parte repetida do prompt e consegue reaproveitar internamente algum processamento daquela parte. E então o benefício é diferente. Você pode ter redução de latência, redução de custo de input ou algum ganho quando usa prompts grandes com partes fixas. Mas você não eliminou completamente a chamada. O provider ainda está no caminho. A rede existe, a dependência externa ainda também existe, o modelo ainda vai gerar uma resposta. Por isso que a pergunta muda.

**[02:28]** No cache da aplicação, a pergunta é, eu preciso chamar o modelo? No cache do provider, a pergunta é, já que eu vou chamar o modelo, existe alguma parte repetida que o provider consegue reaproveitar? Essa distinção parece simples, mas ela muda o desenho do sistema. Se o objetivo é evitar uma chamada repetitiva para que a resposta, porque a resposta já foi calculada e continua válida, isso é um cache de aplicação. Se o objetivo é otimizar prompts longos, com uma parte estática, que grande parte disso acaba não variando, vamos dizer assim, aí o cache do provedor pode ajudar. Um outro ponto é o controle. No cache da aplicação, você controla a chave, você controla o fingerprint, você sabe qual versão do prompt gerou aquela resposta, você sabe qual a versão das regras que estão ativas, você consegue decidir o que entra e o que não entra no cache, você consegue invalidar, você consegue auditar, você consegue retornar o payload que é a origem, se a origem foi de cache de execução, se foi de cache semântico ou se foi de AI model. Agora, no cache do provedor, parte desse controle muda de lugar. Você depende do comportamento do provedor, das regras dele, do modelo usado, do tamanho do prompt, da forma como ele identifica partes repetitivas e também da forma de como ele expõe essas informações de utilização da resposta.

**[03:52]** Isso não é ruim. Ele só não é basicamente a mesma coisa. Na prática, os dois podem conviver. Imagina um sistema com prompt grande, cheio de instrução fixa, exemplos de classificação e regras de formato. Mesmo quando a aplicação precisa chamar um modelo, pode ser interessante estruturar esse prompt de forma, vamos dizer, cache-friendly, para que o provedor consiga reaproveitar o prefixo fixo. Mas se a resposta inteira já foi gerada antes e continua válida, talvez a melhor decisão nem seja... chamar o provedor. Então, a camada da aplicação continua sendo a principal quando falamos de reutilização de resposta. O cache do provedor entra na otimização complementar para as chamadas que ainda precisam acontecer.

**[04:42]** Tem também uma consequência para a observabilidade. Se a resposta veio do cache da aplicação, a aplicação sabe disso claramente. Ela pode registrar que não houve chamada ao modelo, que a resposta veio do cache exato ou do cache semântico, qual chave foi utilizada, em qual tempo retornou e etc. No cache do provedor, a aplicação precisa olhar para os metadados retornados da chamada, quando eles existem, e mesmo assim, a leitura é outra. Você não está medindo... evitei uma chamada. Você está medindo. Chamei o provedor, mas parte da entrada foi reaproveitada. Então, quando vamos falar de cache de provedor, o foco não será substituir o que a gente fez até aqui. O foco vai ser entender como escrever prompts e estruturar chamadas para aproveitar melhor essa camada quando ela fizer sentido.

**[05:33]** Vamos dizer assim, o ponto é para guardar essa ideia, como que eu posso dizer? O cache da aplicação decide se a chamada deve acontecer. Cache do provedor otimiza a chamada que ainda vai acontecer. Aí na próxima aula a gente vai olhar como os principais Providers tratam desse tipo de prompt caching para que você possa, vamos dizer, entender a utilização e saber quando trabalhar com cache de providers dependendo dos principais providers que a gente tem aí no mercado. Beleza? Então vamos nessa.

---

← [Camadas de cache em aplicações com IA](../m05-cache/fc11-m05-a21-camadas-de-cache-em-aplicacoes-com-ia.md) · [Como OpenAI, Anthropic e Gemini tratam prompt caching](../m05-cache/fc11-m05-a23-como-openai-anthropic-e-gemini-tratam-prompt.md) →
