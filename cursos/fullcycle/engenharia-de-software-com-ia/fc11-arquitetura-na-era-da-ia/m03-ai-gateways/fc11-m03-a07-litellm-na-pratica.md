---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 7
titulo: "LiteLLM na prática"
duracao: "04:59"
status: transcrita
conteudo_id: 18291
video_id: "3cee7fce-8e25-4b1f-9f65-f2d45998e811"
temas: []
---

# LiteLLM na prática

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [LiteLLM como primeira implementação da compatibilidade](../m03-ai-gateways/fc11-m03-a06-litellm-como-primeira-implementacao-da.md) · [LiteLLM como Proxy](../m03-ai-gateways/fc11-m03-a08-litellm-como-proxy.md) →

## Transcrição

**[00:00]** Bom pessoal, quando a gente começou com os nossos exemplos, a gente fez um experimento de trabalhar direto com o SDK da OpenAI, depois a gente adicionou o Anthropic e a gente viu a aplicação começar a virar meio bagunçada, cheia de if e etc. E agora... que a gente entende um pouco melhor sobre o LightLLM, eu só queria dar um exemplo bem simples só para constar de como que isso acaba ficando. Então eu estou pedindo aqui para ele não usar frameworks, não usar o LightLLM proxy, porque existe o proxy do LightLLM, mas para ele trabalhar com o LightLLM aqui direto para a gente. Então basicamente é isso que é o prompt, eu vou pedir para ele implementar agora. Implemente arroba o prompt 0... O 3 aqui pra mim. Vamos botar esse cara aqui pra funcionar.

**[00:51]** E prontinho, ele implementou aqui pra gente. Deixa eu diminuir um pouco o zoom disso aqui, galera, para vocês conseguirem ver melhor. Mas aqui agora é o código atual, né? Então, eu tirei aqui basicamente aquelas implementações do OpenAI e da Anthropic, coloquei apenas do LightLLM, né? ele pega o padrão, ele só deixa um provider e etc. para garantir que esses dados das variáveis de ambiente têm o prompt. E agora, o que acontece é o seguinte, ele está aqui nesse nosso caso fazendo um if sobre OpenAI e Anthropic por um motivo, porque eu só tenho a chave dos dois. Ou seja, aqui ele está validando as chaves se eu tenho.

**[01:37]** É basicamente isso que acontece. Mas, uma das coisas aqui bem interessantes também é, ele está fazendo uma outra validação, que é o input do modelo. Então aqui basicamente é validação do que esse cara está trabalhando. Eu não precisaria ter absolutamente nada disso caso eu quisesse. E eu estou dizendo isso por quê? Porque parece que o código nosso está gigante, mas na realidade metade desse nosso código aqui é validação da forma como que as coisas estão vindo aqui para a gente. Mas é aqui que a coisa acaba ficando legal. Por quê? Olha só, eu estou dando response completion, estou passando qual é o modelo, né? E aqui eu tenho a pergunta e o resultado.

**[02:23]** Posso passar temperatura, max tokens e acabou. Ou seja, eu não estou mais agora preocupado, na realidade, de ter que ficar usando um SDK para cada coisa. Basicamente, o que eu fiz é, eu escolho qual modelo que eu quero trabalhar e ele roda isso aqui para mim. Eu acho que, não sei se ele instalou a dependência do pip install -r requirements.txt, a dependência do LightLLM. Vamos lá.

**[03:11]** E agora eu acho que vai. Pronto. Então, se você perceber agora, o que acontece? Eu estou fazendo a mesma coisa que antes, mas com o LightLLM, agora eu não tenho que mais me preocupar com aquilo que eu estava antes. Tá? Então, aqui tem a questão, o System Prompt. Se eu quiser aqui, diminuir o meu código, aqui eu posso tirar essa validação, eu acredito, eu acredito também que eu posso tirar esse cara aqui. E aqui... Se eu quiser, modo input, esse cara aqui, eu posso tirar esse cara aqui também, eu acredito. Se eu quiser dar um build, se tiver modo input, o modo input é esse, se não, ele coloca o provider ou esse. Então, eu vou colocar o modelo dessa forma aqui e eu acho que vai rodar. E aqui o nosso try.

**[04:09]** Vamos ver se esse cara funciona ou se eu removi coisa demais. Aí vai funcionar. Então, se você perceber... O que acontece? Eu tenho meu programa extremamente simples, é só eu trocar minha variável de ambiente, mas agora, se eu quiser adicionar o Gemini, se eu quiser adicionar quem eu quiser, eu simplesmente mudo o modelo, mas a minha interface é exatamente a mesma. E é essa facilidade que o Lite LLM traz aqui para a gente. Então, isso aqui mudou o jogo aqui para mim. Essa única chamada, ela consegue suportar todos os modelos. Mas novamente, não existe bala de prata, nem todo modelo é igual, não pode ser tratado igual. O que esse cara faz, ele tenta ao máximo padronizar a entrada e a saída. Mas essa que é a ideia de a gente trabalhar, por exemplo, com o Lite LLM.

---

← [LiteLLM como primeira implementação da compatibilidade](../m03-ai-gateways/fc11-m03-a06-litellm-como-primeira-implementacao-da.md) · [LiteLLM como Proxy](../m03-ai-gateways/fc11-m03-a08-litellm-como-proxy.md) →
