---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 13
titulo: "Resiliência - timeout, retry e fallback"
duracao: "04:29"
status: transcrita
conteudo_id: 18297
video_id: "e747c4e7-6866-44cc-98e9-b6d3e92c3562"
temas: []
---

# Resiliência - timeout, retry e fallback

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [Governança mínima - acesso, custo e limites](../m03-ai-gateways/fc11-m03-a12-governanca-minima-acesso-custo-e-limites.md) · [LiteLLM Proxy na prática](../m03-ai-gateways/fc11-m03-a14-litellm-proxy-na-pratica.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? Agora que a gente falou sobre capacidades internas, acesso, custo, limite, a gente precisa olhar para um outro ponto importante de uma gateway, que é a resiliência. Quando uma aplicação começa a depender de modelos de AI, ela também passa a depender de disponibilidade, da latência e dos limites dos providers. E isso precisa ser considerado ali muito no desenho. A primeira peça aqui é o timeout. Timeout é uma decisão simples, mas assim, é muito importante. A aplicação não pode ficar esperando indefinidamente uma resposta do modelo. Se o provider demora demais, se a rede oscila, se o modelo está lento, em algum momento o sistema precisa decidir que aquela chamada passou do tempo aceitável. Mas esse tempo aceitável muda conforme o caso de uso.

**[00:46]** Uma resposta em uma tela de atendimento talvez precise voltar rápida. Uma análise longa de um documento talvez possa demorar um pouquinho mais. Um processo em lote pode talvez rodar ali em segundo plano. Então o timeout não deveria ser um número aleatório igual para tudo. Depois disso vem retry. Retry é tentar novamente... quando uma falha aparece temporária. Então, por exemplo, a gente tem uma oscilação de rede, um erro transitório do provider, um limite momentâneo ali que teve alguma falha e, de forma geral, essa falha desaparece alguns segundos depois. Mas o retry também precisa de critério. Se você tenta de novo sem pensar, pode piorar o problema. Você aumenta a latência, aumenta custo e ainda coloca mais pressão em um provider que, às vezes, já está falhando. Então, o retry... precisa ter limite, você precisa ter tempo entre tentativas, você precisa fazer sentido no final das contas para aquele fluxo que você está trabalhando.

**[01:47]** E depois disso vem o famoso fallback técnico, o fallback. O fallback é uma... tentativa de um outro caminho quando o caminho principal acaba falhando. Então, pode ser um modelo, um outro deployment, um outro provider ou alguma outra configuração. Então, isso é útil, porque ele evita que uma chamada pontual derrube tudo. Mas, em IA, um cuidado que a gente não pode ignorar. Trocar o caminho técnico não garante que... a mesma resposta vai ser equivalente. Então, se você troca de um modelo para o outro, a chamada pode funcionar, mas a resposta pode mudar de qualidade, de formato, de estilo e de comportamento. Então, um modelo pode seguir melhor uma instrução, o outro pode lidar melhor com o JSON, o outro pode melhorar a sua parte de velocidade, mas ser pior, sei lá, numa análise mais aprofundada. Então, o fallback técnico responde apenas uma pergunta.

**[02:46]** Eu consegui tentar outro caminho? E ele responde sozinho ali. Essa nova resposta ainda é boa para esse caso de uso, entende? Então, a questão é ali. Não consegui, Deixa eu tentar para esse caminho, mas esse caminho que eu vou tentar, A resposta que ele vai trazer é boa o suficiente? E a segunda pergunta já entra em política arquitetural. E isso é o que a gente vai discutir, inclusive, nos próximos vídeos. Por enquanto, O ponto é entender que uma gateway Pode concentrar mecanismos importantes de resiliência. Ela pode aplicar timeout, Pode fazer o retry, pode... fazer políticas de fallback, registrar falhas e etc. Mas muitos desses mecanismos precisam ser usados com intenção. Não são números, Isso não pode sair chutado da sua cabeça.

**[03:34]** E é por isso que conhecimento em arquitetura, De forma geral, faz muita diferença. Porque isso acaba mudando também, Não somente a parte financeira, mas muda a infraestrutura e também a aplicabilidade, A utilização da aplicação para o usuário final. Então a ideia é, Uma gateway não serve apenas para encaminhar chamadas, Ela também ajuda a proteger o sistema contra falhas, Lentidão e responsabilidade. Mas ali o limite continua muito claro, A ferramenta sempre vai poder fazer um fallback. O grande ponto aqui é, Para onde a gente vai fazer esse fallback? Será que é possível? Será que a gente pode degradar? Uma resposta e fazer alguma coisa a mais. Então, Essas decisões que acabam sempre entrando e diferenciando, Na realidade, um desenvolvedor, um arquiteto de outro.

**[04:22]** Porque, no final das contas, isso aí, no mundo da IA, faz muita diferença.

---

← [Governança mínima - acesso, custo e limites](../m03-ai-gateways/fc11-m03-a12-governanca-minima-acesso-custo-e-limites.md) · [LiteLLM Proxy na prática](../m03-ai-gateways/fc11-m03-a14-litellm-proxy-na-pratica.md) →
