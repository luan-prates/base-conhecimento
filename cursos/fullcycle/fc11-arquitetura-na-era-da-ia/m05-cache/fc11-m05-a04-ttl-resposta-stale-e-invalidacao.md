---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 4
titulo: "TTL, resposta stale e invalidação"
duracao: "03:47"
status: transcrita
conteudo_id: 18338
video_id: "b4cef044-6504-493b-8f23-603e04ec83da"
temas: []
---

# TTL, resposta stale e invalidação

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Hit, miss e cache-aside](../m05-cache/fc11-m05-a03-hit-miss-e-cache-aside.md) · [Analisador sem cache](../m05-cache/fc11-m05-a05-analisador-sem-cache.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente falou sobre hit, miss e cache aside. Ou seja, a aplicação procura primeiro no cache, se encontrar uma resposta válida, ela evita chamar a IA. Se ela não encontrar, ela chama o modelo, recebe a resposta e pode salvar aquilo para usar depois. Agora entra uma pergunta importante. Por quanto tempo essa resposta continua válida? E é aí que entram TTL, resposta stale e invalidação. TTL significa Time to Live. Na prática, é o tempo de vida daquele item no cache. Você salva uma resposta e diz. Essa resposta pode ser reutilizada por 5 minutos, 1 hora, 1 dia ou qualquer intervalo que faça sentido para aquele fluxo. Em aplicações tradicionais, isso já é comum.

**[00:48]** Mas em aplicações com IA, o TTL precisa ser pensado com um pouco mais de cuidado. porque a resposta do modelo pode estar ligada a uma regra de negócio, a uma versão de prompt, a um contexto ou uma decisão que pode mudar. Vamos continuar com o exemplo do analisador de tickets. Se a aplicação classifica uma mensagem como billing, talvez faça sentido reaproveitar essa classificação por algum tempo. Se a mesma mensagem aparecer de novo poucos minutos depois, provavelmente não tem motivo para eu chamar o modelo novamente. Agora, se a regra de classificação mudou, se o prompt foi ajustado ou se a forma de tratar tickets de cobrança mudou, aquele cache pode não ser mais confiável. E esse aí é o ponto central.

**[01:36]** O cache não expira só porque o tempo passou. Às vezes ele precisa ser invalidado porque o contexto mudou. E aí a ideia de resposta stale. Uma resposta stale é uma resposta antiga. Ela pode estar tecnicamente disponível no cache, mas talvez não represente mais a melhor resposta para aquele momento atual. Em alguns fluxos isso pode ser até aceitável, em outros não. Por exemplo, se eu estou gerando uma sugestão genérica de categoria para um ticket, talvez uma resposta um pouco antiga ainda seja aceitável. Mas se eu estou tomando uma decisão sensível quando uma regra recém -alterada ou eu estou lidando com algo que depende de alguma informação atualizada, reutilizar uma resposta antiga pode ser um grande problema.

**[02:25]** Então a pergunta não é simplesmente o cash expirou ou não expirou. A pergunta melhor é... Essa resposta ainda pode ser usada com segurança? A invalidação é justamente o mecanismo para tirar uma resposta do jogo. Pode ser por um tempo, usando o TTL, pode ser de forma manual, quando alguém muda alguma regra, pode ser por versão, quando o prompt muda, e pode ser por tipo de análise, quando aquele fluxo não aceita a reutilização depois de um determinado período. Por isso... Mais pra frente, quando a gente for falar de fingerprint, a gente vai incluir informações como a versão do prompt, a versão das regras, na chave do cache. Assim, quando o prompt muda, A aplicação, naturalmente, para de reutilizar as respostas antigas daquele contexto.

**[03:18]** Então, guarda essa ideia. TTL é uma forma simples de controlar o tempo de vida. Resposta STALE é um alerta de que algo pode estar antigo. Invalidação é a decisão de não usar mais aquele cache. E na próxima aula, a gente vai sair um pouco da teoria e ver aí o nosso analisador de tickets ainda sem cache, justamente para medir o comportamento inicial antes de a gente começar a otimizar.

---

← [Hit, miss e cache-aside](../m05-cache/fc11-m05-a03-hit-miss-e-cache-aside.md) · [Analisador sem cache](../m05-cache/fc11-m05-a05-analisador-sem-cache.md) →
