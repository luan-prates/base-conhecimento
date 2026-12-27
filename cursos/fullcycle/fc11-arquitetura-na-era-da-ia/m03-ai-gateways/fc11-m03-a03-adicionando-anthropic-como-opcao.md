---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 3
titulo: "Adicionando Anthropic como opção"
duracao: "04:28"
status: transcrita
conteudo_id: 18287
video_id: "5364a7e3-9e69-4ee1-9226-c7270bf7d7c3"
temas: []
---

# Adicionando Anthropic como opção

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [Chando OpenIA com SDK](../m03-ai-gateways/fc11-m03-a02-chando-openia-com-sdk.md) · [Entendendo AI Gateway](../m03-ai-gateways/fc11-m03-a04-entendendo-ai-gateway.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente viu, na realidade, basicamente a implementação comum de uma chamada e um chat completion chamado direto da OpenAI. Agora a gente pode ter, na realidade, um segundo prompt que eu tenho aqui, que é para fazer essa implementação no final das contas, mas também com o modelo da Anthropic. Então, basicamente, o que eu estou pedindo aqui é para adicionar o modelo da Anthropic no meio dessa história. Aqui não é 5.4, eu vou colocar aqui 4.1, só para ele não gerar besteira. E, basicamente, é isso. Então, eu vou pedir para ele implementar, implemente, arroba aqui o prompt 2, e vamos ver esse cara trabalhar aqui.

**[00:49]** Pra gente, tá? Então, a ideia principal agora, no final das contas, é fazer com que ele coloque tanto o suporte pra OpenAI, quanto o suporte aqui pra Anthropic, tá? Então, vamos trabalhar aqui nessa, vamos aguardar ele fazer a implementação, que de forma geral é simples, né? Ele só tá adicionando ali no requirements o Anthropic e provavelmente vai encher de if esse nosso main.py aqui pra gente. Vamos lá, ele também criou as API Keys, AI Model, e está mudando os nossos IFs aqui que a gente precisa. Está dando um instalar, e eu acho que ele terminou de forma geral. Vamos ver aqui.

**[01:39]** Então, basicamente, o que ele fez aqui, galera? Ele está importando dois SDKs. Pegou o provider, tem o mesmo system prompt e agora começa o if. E agora que as coisas começam a trabalhar de uma forma meio que difícil, porque se for OpenAI, o grande ponto aqui é que ele vai utilizar o SDK do OpenAI e perceba a assinatura, client.chat.completions aqui para a gente. Agora, se for utilizar o provider que é Anthropic, o que vai acontecer? Na realidade, usar client.messages.create. Então, a gente já começa a perceber que não há nenhuma interface que deixe esses dois caras aqui parecidos de forma geral, tá? Então, isso aí que a gente tem que acabar se tocando. Então, eu tenho aqui o meu ponto env, por exemplo, onde eu tenho, tô falando provider Anthropic e o meu, como se diz, o meu...

**[02:44]** Meu cara aqui, o meu modelo é o CloudSonic 4.6. E aqui, basicamente, eu consigo trocar, né? Então, naquela hora eu estava rodando com o OpenAI, agora aqui eu estou rodando com o Anthropic. Basicamente é isso. Mas o aprendizado aqui não é você sair sabendo fazer uma chamada para IA, né? Aqui, ele respondeu. O ponto principal aqui é você entender o nível de perigo. Eu não quero ficar chovendo no molhado, mas... Eu acho que a principal aprendizagem aqui é, veja como que esses, os SDKs, eles trabalham diferentes, têm recursos diferentes, tá? E eu vou mais longe, tá? Se eu pegar aqui, o GPT 5.4 Mini, ele mesmo entre si, 5.4 Mini.

**[03:33]** Eu acho que é isso. Não preciso nem mudar aqui, Se eu mudar as minhas variáveis de ambiente, né? Vou colocar aqui, OpenAI, GPT. 5.4-mini. Eu acho que é isso. Olha só. Vamos ver aqui. Olha o que aconteceu. Esse modelo, que é da própria OpenAI, com o seu próprio SDK, está dando erro para mim. Por quê? A versão de 5, ali para cima, do 5.4, por exemplo, ele não tem o Max Token, basicamente. Ele tem Max Completion Token, ao invés de Max Token. Então, dentro do próprio SDK, ainda a gente já começa a ter os próprios problemas. Então, a gente realmente precisa de uma interface que nos ajude, inclusive, a evitar esse tipo de problema.

**[04:21]** Fechou? Então, é isso, galera, que eu queria mostrar, somente para a gente não ficar muito na teoria, e no próximo vídeo a gente continua.

---

← [Chando OpenIA com SDK](../m03-ai-gateways/fc11-m03-a02-chando-openia-com-sdk.md) · [Entendendo AI Gateway](../m03-ai-gateways/fc11-m03-a04-entendendo-ai-gateway.md) →
