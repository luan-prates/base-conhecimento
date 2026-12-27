---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 16
titulo: "Adicionando e alternando modelos no Proxy"
duracao: "06:12"
status: transcrita
conteudo_id: 18327
video_id: "9d8a9898-ede9-435b-a147-9b4ec65214c7"
temas: []
---

# Adicionando e alternando modelos no Proxy

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [LiteLLM Proxy na prática - parte 2](../m03-ai-gateways/fc11-m03-a15-litellm-proxy-na-pratica-parte-2.md) · [Fallback técnico](../m03-ai-gateways/fc11-m03-a17-fallback-tecnico.md) →

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior, a gente viu ali na prática nós chamando, a gente estava chamando o nosso proxy usando a nossa aplicação main.py, onde o nosso proxy, a gente tem um modelo cadastrado chamado, como é o nome do nosso model? Developer Assistant, por padrão. Então, o que isso significa? Que quando a gente chama a nossa aplicação, minha aplicação não sabe... qual modelo que o Developer Assistant utiliza, ou seja, a minha aplicação trata o Developer Assistant como um modelo, mas eu sei que na configuração do meu proxy, o Developer Assistant, o que acontece? Esse cara, ele já é um cara que está sendo mascarado pelo nosso proxy, que está utilizando o GPT ali por trás, tá? Então, a nossa mudança agora aqui que eu acabei de fazer, na realidade, é o seguinte.

**[00:58]** Aqui no meu config.yaml, o que eu fiz? Eu adicionei um novo modelo, tá? Ou seja, mas ao invés de utilizar o meu Developer Assistant, eu criei um outro cara chamado Architecture Advisor e ao invés de utilizar o GPT 4.1 mini, eu estou utilizando o CloudSonic 4.6 e ambos têm a API key, tá? Só para você saber, tá? Aqui no meu .env, eu criei mais uma variável de ambiente. onde eu tenho a Anthropic API Key. Eu não sei se eu restartei o meu proxy, tá? Deixa eu dar um docker compose, docker compose, deixa eu dar um docker compose down, vai, só para garantir, e eu dar um docker compose up -d.

**[01:46]** Poderia dar um restart, mas vamos aguardar esse cara subir um pouquinho. Então, o que acontece agora, tá? Quando eu rodei isso, o meu proxy carregou, E agora ele está iniciando e ele vai reconhecer esse meu Architecture Advisor. Então, primeira coisa, se eu rodar o meu Python main.py, o que vai acontecer é, não vai mudar nenhum comportamento, porque ele vai estar chamando aquele modelo inicial, que é o que a gente chamou no vídeo anterior, que é o Developer Assistant. Mas agora, o que acontece? Se eu chegar e mudar o meu model, Então eu posso, eu acho que se eu chegar aqui dessa forma e colocar model igual a Architecture Advisor e chamar o Python main.py, vamos ver o que vai rolar.

**[02:49]** Vamos ver se ele mudou. Ele está com o Developer Assistant. Deixa eu ver. Deixa eu só mudar aqui, vai. Por que ele não chamou o meu Architecture Advisor? Alguma besteira minha na hora de passar essa variável de ambiente aqui. Espera aí. Eu vou pegar meu ArchitectureAdvisor, deixa eu colocar ele aqui como ModelName, eu não sei porque que ele não... Ah, já sei. Aqui no meu .env, eu posso colocar aqui no final das contas quem que é o meu... a minha variável padrão de modelo, na realidade. Deixa eu só pegar aqui no meu main.py, eu tenho uma variável chamada Model, tá? E nessa minha variável model, eu posso colocar aqui no meu ponto env.

**[03:39]** Em vez de colocar esse cara, eu vou colocar o meu Developer Assistant. E eu já entendi o porquê que ele não está colocando, porque ele está usando como AI model. Basicamente é por conta disso. Por isso que não funcionou. Eu vou colocar aqui de qualquer forma. Mas... Cadê o nosso camarada? Como que era o nome dele? Cadê? Nossa, aqui. Pronto. Architecture Advisor. Então, eu posso colocar aqui Architecture Advisor ou eu poderia colocar aqui AI Model, AI Gateway Model. Então, por isso que essa minha variável não funcionou. Ela não funcionou porque eu coloquei a variável errada.

**[04:26]** Não era Model, era AI Gateway Model. Mas aqui eu já passei. Então, vamos ver o que vai rolar agora. Vamos lá. Aguardando uns segundinhos, pelo jeito o Cloud Sonnet está demorando mais. Mas, olha só. Modelo, Architecture, Advisor. A pergunta e a resposta que a gente teve. Então, nesse momento, o que aconteceu? A minha aplicação está chamando esse módulo, mas eu sei que por trás dos panos, ela está utilizando o quem? O meu Cloud Sonnet, aqui nesse caso. Então, está aqui na minha módulo list.

**[05:11]** E eu não estou utilizando agora o Developer Assistant. Então, isso é uma forma de a gente ver que, uma vez que você está desenvolvendo uma aplicação na sua empresa, e você tiver uma AI Gateway, os seus desenvolvedores, você e etc., não precisam ficar grudados ou tentando ter detalhes ali de qual modelo você vai utilizar. E daí a gente vai entrando naquele aspecto que eu falei. Você não começa a chamar modelos tipo GPT, não sei o que, Cloud, não sei o que, Gemini, não sei o que, baseado no modelo, mas sim pela intenção de uso. Entendeu? E pela intenção é muito melhor, porque eu não fico mais preocupado com parâmetro, com nada. Eu sei que eu preciso de um assistente desenvolvedor. Eu sei que eu preciso de um arquiteto.

**[05:57]** Eu sei que eu preciso de um cara do financeiro. E aí as coisas vão ficando mais fáceis. Próximo vídeo, a gente vai dar mais um passo aqui de mudança pra ficar mais claro pra vocês outros aspectos que agora a gente vai começar a trazer aqui com o Lite LLM Proxy.

---

← [LiteLLM Proxy na prática - parte 2](../m03-ai-gateways/fc11-m03-a15-litellm-proxy-na-pratica-parte-2.md) · [Fallback técnico](../m03-ai-gateways/fc11-m03-a17-fallback-tecnico.md) →
