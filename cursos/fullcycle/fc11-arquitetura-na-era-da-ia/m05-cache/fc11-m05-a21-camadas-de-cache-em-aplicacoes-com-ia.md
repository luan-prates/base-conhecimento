---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 21
titulo: "Camadas de cache em aplicações com IA"
duracao: "05:55"
status: transcrita
conteudo_id: 18356
video_id: "2a19267b-f5f4-409e-adba-f39b37af8581"
temas: []
---

# Camadas de cache em aplicações com IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Refazendo exemplo utilizando LangChain](../m05-cache/fc11-m05-a20-refazendo-exemplo-utilizando-langchain.md) · [Cache da aplicação não é cache do provider](../m05-cache/fc11-m05-a22-cache-da-aplicacao-nao-e-cache-do-provider.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente fechou o fluxo do cache semântico dentro do nosso analisador de tickets. A aplicação já consegue tentar o cache exato, depois o cache semântico, e daí é só chamar IA quando nenhum desses dois tipos de cache acaba resolvendo. Agora eu quero dar um passo para trás e organizar isso como se fosse um mapa mais arquitetural. onde o cache pode existir em uma aplicação com IA. Até aqui, a maior parte do que a gente fez estava dentro da aplicação. Primeiro como um cache exato, usando o fingerprint, depois como um cache semântico, usando embeddings, com o pgVector e o Threshold. E esse cache dentro da aplicação é o mais importante para a decisão de negócio, porque é ali que a gente sabe que a gente está reutilizando em qual versão do prompt, em qual versão da regra, em qual a capacidade do modelo e qual a política.

**[00:59]** Esse ponto é essencial, porque o cache da aplicação não é só uma otimização técnica. Ele conhece o significado da resposta. Ele sabe se aquela classificação de ticket ainda faz sentido. Ele sabe se aquele resultado pode ser devolvido diretamente ou se precisa chamar algum modelo novo. Então, quando a gente está falando de cache exato e cache semântico, nós estamos falando de uma camada que participa da decisão do produto. Mas essa não é a única camada possível. Uma segunda chamada pode estar no gateway ou no proxy de A. No capítulo anterior, a gente falou bastante sobre gateway, proxy, fallback e etc. Essa chamada também pode ter algum tipo de cache, só que o papel dela tende a ser diferente.

**[01:48]** Um gateway normalmente enxerga chamadas passando por ele. Ele pode aplicar regras mais transversais, como limitar chamadas repetitivas, registrar uso, padronizar logs, controlar retry, ou até evitar algumas chamadas muito óbvias dependendo da arquitetura. Mas tenha um cuidado, o Gateway nem sempre conhece o domínio da aplicação. Ele pode enxergar o prompt, o modelo, a rota, os headers, o usuário, o custo, a latência, mas talvez ele não saiba se aquela resposta continua válida para uma regra específica dentro do negócio. Por isso que o cache no gateway pode ser útil, mas não deve automaticamente substituir a decisão de cache de dentro da aplicação.

**[02:34]** A terceira camada é o cache do próprio provider. Entram mecanismos como prompt caching, token caching ou cache de conteúdo, dependendo do provider. A ideia geral é que partes repetidas, vamos dizer assim, do prompt, possam ser reaproveitadas para reduzir o custo ou a latência. Só que isso é diferente do cache que a gente implementou. Quando a aplicação retorna o cache exato ou semântico, a chamada para o modelo de chat nem acontece. Já o cache do provider, a chamada acontece ainda normalmente. O provider apenas consegue reaproveitar uma parte do processamento. Porque ele já conhece o começo do prompt, e também muitas vezes quando o conteúdo é grande.

**[03:25]** Então ele já viu que aquele conteúdo apareceu antes. Então nesse caso a pergunta muda. No cache da aplicação, a pergunta é: eu preciso chamar a IA? Agora, no cache do provider, a pergunta é: já que eu vou chamar a IA, existe alguma parte dessa entrada que o provider consegue reaproveitar? E essa diferença parece pequena, mas ela muda bastante também a arquitetura. Por exemplo, se sua aplicação tem um prompt grande com instruções fixas, regras, exemplos de pedaços de variáveis no final, por exemplo, o cache do provider pode ajudar bastante. Mas se você quer evitar completamente uma nova chamada porque aquela resposta já foi calculada, isso continua sendo responsabilidade da aplicação ou de uma chamada sua.

**[04:16]** Então, quando a gente fala em camadas de cache em aplicações com IA, não é para a gente sair colocando cache em todo lugar. É para a gente conseguir entender o papel de cada camada. A aplicação boa para cachear decisões e respostas com contexto de negócio, essa camada de aplicação é fantástica. O gateway é bom para controle transversal das chamadas. E o provider é bom para otimizar partes repetidas do prompt que continuam passando por ele. O erro seria então tentar tratar... todas essas camadas como se elas fossem a mesma coisa. Então, se eu acho que o cache do provider resolve o problema de cache de resposta, eu posso continuar apagando chamadas desnecessárias.

**[05:01]** Se eu coloco o cache no gateway sem considerar a versão ou a regra do prompt, eu posso reutilizar a resposta em um contexto errado. Se eu coloco tudo dentro da aplicação sem pensar em provider caching, eu posso perder uma otimização importante em prompts que são muito grandes e repetitivos. Então, o ponto... essa aula é realmente organizar esse mapa. O cache, ele não é uma única peça. Em aplicações com IA, ele pode aparecer em lugares diferentes, com responsabilidades diferentes. O mais importante é você saber qual pergunta cada camada está respondendo. A aplicação pergunta se pode realizar uma resposta, o gateway ajuda a controlar, a padronizar chamadas e o provider, ele tenta reaproveitar partes repetidas do nosso prompt. Beleza? Então, na próxima aula, a gente segue por aí.

---

← [Refazendo exemplo utilizando LangChain](../m05-cache/fc11-m05-a20-refazendo-exemplo-utilizando-langchain.md) · [Cache da aplicação não é cache do provider](../m05-cache/fc11-m05-a22-cache-da-aplicacao-nao-e-cache-do-provider.md) →
