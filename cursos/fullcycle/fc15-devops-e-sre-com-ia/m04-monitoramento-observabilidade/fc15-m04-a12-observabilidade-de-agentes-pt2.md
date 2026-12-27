---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Monitoramento & Observabilidade"
aula: 12
titulo: "Observabilidade de Agentes pt2"
duracao: "09:15"
status: transcrita
conteudo_id: 18537
video_id: "6a8b1b2e-5a1a-4a42-8fc6-54c294379341"
temas: []
---

# Observabilidade de Agentes pt2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Monitoramento & Observabilidade](fc15-m04-monitoramento-observabilidade.md)

← [Observabilidade de Agentes pt1](../m04-monitoramento-observabilidade/fc15-m04-a11-observabilidade-de-agentes-pt1.md) · [Observabilidade de Agentes pt3](../m04-monitoramento-observabilidade/fc15-m04-a13-observabilidade-de-agentes-pt3.md) →

## Transcrição

**[00:00]** Então, vamos lá, vamos fazer aquele teste lá dentro daquele agent que a gente criou, Kubernetes Trash World, troubleshooters, na verdade. Vamos perguntar aqui, listar quais são meus pods dentro do meu namespace de observabilidade. Vamos ver. Ele vai fazer a chamada aqui das funções. Em teoria vai fazer essa chamada e passar lá para o Langfield já. Assim que ele começar a processar. Ok. Fez a primeira chamada. A gente já tem o tracing aqui. O pré-tracing.

**[00:46]** Que provavelmente é 8 e 10. 8 e 10. Está aqui. A gente já tem um pré-tracing aqui. List. E provavelmente esse trace agora já foi atualizado porque a resposta já veio. Então vamos pegar aqui. Ele listou para mim quais são os meus pods lá dentro. Vamos dar uma olhada? Ah, ele colocou aqui todos os detalhes para mim, então o list que teve, etc. E minha resposta está tudo aqui, bem descrito, com os dias, horários, todas essas partes aqui que a gente tem lá dentro da geração. E aqui o LLM Response, que é a parte de Intimidation. Então está tudo... bem descrito aqui para a gente conseguir ver o que está acontecendo, tá? Deixa eu ver se tem uma parte de tools aqui.

**[01:40]** Tool aqui, tool call. A gente consegue ver as tools aqui. Namespace, olha lá. Então ele mostrou aqui que ele fez a chamada dessa tool. Então a gente tem aqui a tool, olha lá. Todas as tools que ele fez a chamada estão descritas aqui no metadata. Entendeu? O script está bem simples, se você quiser aprimorar ele, colocar mais pontos ali de entrada do LingFuse, é possível também, porque o LingFuse tem várias outras possibilidades, você conseguir rastrear sessões de usuário também, então você consegue ver a sessão completa do usuário, aqui a gente tem a sessão, está vendo? Aqui a gente tem também a sessão, a primeira sessão que eu fiz, então a gente consegue ver, vamos ver se está certinha a sessão? Então vamos ver qual, vamos lá, vou perguntar.

**[02:27]** Pegar o status deles, vou pedir para ele pegar o status dele aqui, dos meus pods. Ok, está listando, pegando o resource, está fazendo cinco chamadas de tools aqui, e pegando o status de cada um dos meus pods aqui. Ok, temos os status, running, pod 1 de 1, 5 de antes, detalhes do pod, tempo, aqui tem vários detalhes do meu pod. Então, ele pegou só o do tempo, não sei porquê. Provavelmente por causa de contexto, tamanho de contexto. Prometheus, engraçado, ele pegou só o do tempo, mas não tem problema. Aqui a gente pode olhar que ele atualizou a sessão.

**[03:14]** Vamos pegar nossa sessão aqui. A gente tem atualizado aqui o nosso detalhe do que aconteceu. Então a gente tem uma sessão completa com todos os Dados aqui que foram enviados e assim por diante. Legal? Então, a gente vê em Traces aqui, vamos pegar, aqui tem uma latência e a gente consegue ver o chat completo. A primeira pergunta que eu fiz, aqui a resposta, a segunda pergunta que eu fiz, aqui a resposta e assim por diante. Então, a gente consegue ter uma rastreabilidade 100% aqui. Além de conseguir criar, essa versão não tem, mas na versão mais nova tem o LLMT Django. onde a gente consegue fazer, as duties, né? Que a gente consegue fazer, julgar com o outro LLM se aquela resposta foi ok, se aquela resposta foi como esperado e assim por diante, tá bom?

**[04:10]** Então a gente consegue fazer tudo isso aqui, tá? Ah, e na última aula, faltou eu criar o agent do Prometheus. Deixei essa missão pra vocês aí, mas vamos criar ele aqui agora, pra gente validar o Prometheus. Temos aqui a ferramenta dele. O prompt dele. Vamos colocar aqui. O prompt dele. Vou mandar para vocês também. Vai estar disponível. A gente vai selecionar nosso modelo 3.5. E vamos dar o nome dele aqui de Prometheus Analyst. Prometheus Analyst. Analyst. Ok. Prometheus Analyst. Então a gente vai ter aqui o modelo, já selecionamos, a gente vai colocar só aqui o padrão de função, padrão, chamado de função, colocamos ali e vamos selecionar a ferramenta Prometheus aqui.

**[05:07]** Então vamos falar com ela agora. Vamos fazer alguma pergunta aqui de Prometheus? Quero saber, deixa eu ver aqui uma pergunta interessante. que a gente pode fazer quero saber quero saber o server duration em milissegundos do meu sistema app api vamos ver se ele vai me entregar esse resultado vamos esperar lembrando que o tracer já está indo lá para o link fiz também Not found. Ele conseguiu achar mais algumas coisas aqui. Query range.

**[06:12]** Targets. Está puxando algumas coisas para a gente aqui. Vamos ver. Conseguiu achar alguma coisa. Hotel collector. Job. API. Conseguiu achar aqui. Vamos ver o que a gente tem. Ficou lento aqui. Será que o LLM já está agarrando aqui de novo? Pode ser que sim. Vamos ver aqui o LLM Studio. Não, ele está processando ele ali não. Quem ficou lento agora foi o OpenAPI. Vou recadar na página aqui e ver o que ele vai fazer. Vamos dar uma olhada aqui na nossa stack.

**[07:18]** Vamos ver nossos pods. Olha, o OpenAPI, o LingFuse reiniciou duas vezes aqui. Tivemos algum probleminha no LingFuse. Reach from project grid only. Mas o OpenAPI está de pé. Cadê ele? Open UI. Está aqui embaixo. Está de pé. Só que ele teve um probleminha. Vamos ver qual foi o probleminha. Open UI. Vamos tirar ele aqui. Tentar ir para a primeira página. Acho que ele deu uma travada geral aqui. Morreu.

**[08:06]** Acontece. Acontece na metade da demo. Vamos lá. Vamos reiniciar ele. Já que não quer funcionar, a gente aplica a solução aqui de reiniciar. Ele morreu de vez. Ok. Temos ele de volta. Vamos ver. Está explicada a memória do sistema. Está lá no talo. Vamos ejetar aqui. E subir de novo. E colocar um contexto um pouquinho maior aqui. 15 mil. Colocar esse aqui. E vamos subir o modelo de novo. Vamos voltar aqui para o OpenAPI. Deixa eu dar um pause aqui, pessoal. Até eu resolver esse OpenAPI.

**[09:09]** E assim que ele estiver up novamente. Eu retomo aqui só para a gente fazer o último teste.

---

← [Observabilidade de Agentes pt1](../m04-monitoramento-observabilidade/fc15-m04-a11-observabilidade-de-agentes-pt1.md) · [Observabilidade de Agentes pt3](../m04-monitoramento-observabilidade/fc15-m04-a13-observabilidade-de-agentes-pt3.md) →
