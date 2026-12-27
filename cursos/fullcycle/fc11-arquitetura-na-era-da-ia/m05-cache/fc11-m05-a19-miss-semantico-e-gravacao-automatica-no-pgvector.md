---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 19
titulo: "Miss semântico e gravação automática no pgvector"
duracao: "04:26"
status: transcrita
conteudo_id: 18354
video_id: "1c748057-60b0-4f2d-89e6-266ca453c4d8"
temas: []
---

# Miss semântico e gravação automática no pgvector

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Integrando cache semântico no endpoint de tickets](../m05-cache/fc11-m05-a18-integrando-cache-semantico-no-endpoint-de-tickets.md) · [Refazendo exemplo utilizando LangChain](../m05-cache/fc11-m05-a20-refazendo-exemplo-utilizando-langchain.md) →

## Transcrição

**[00:00]** Bom, pessoal, e agora a gente vai aqui nessa nossa última parte, que no final das contas segue bem a mesma estrutura da última que a gente fez, porém, o que acontece? A única diferença é que quando não há nada, ou seja, quando a IA não, a IA não, quando o nosso sistema não consegue dar nenhum hit, nem no semântico e nem no hit exato, o que vai acontecer? ele vai guardar isso tanto na memória, mas ele também vai salvar isso no cache semântico também. Então daí, isso vai me ajudar, porque se em algum momento eu fizer uma pergunta parecida, eu vou usar o cache semântico por conta dessa pergunta anterior.

**[00:49]** Eu zerei meu banco de dados, dei um docker-compose down -v para zerar meu banco, subi de novo o banco de dados, e aqui... O que eu fiz? Deixei mais organizado para ficar mais fácil para testar. Então, threshold 0.9 é o padrão, mas estou dando aqui somente para a gente deixar certo. E aqui, a primeira coisa, eu vou mandar a minha primeira mensagem sem nenhum cache. Então, vai chamar a IA e vai salvar no PG Vector. Então, o source aqui vai ser como AI model. Então, deixa eu dar um send aqui. Beleza, então ele deu um cache miss, a IA foi chamada, o semantic cache foi rejeitado, porque não tinha nenhum, chamou a IA true, foi salvo no cache, teve o item ID lá no nosso banco de dados, teve uma chamada IA e a chamada foi cancelada aqui.

**[01:40]** Se você olhar, o AI model é o source, porque ele teve que chamar a IA. Agora, o que eu vou fazer? Eu vou fazer a mesma busca, com a mesma palavra aqui. Então, quando eu der um send request, ele vai dar um exato hit. Por quê? Estava na memória aquilo ali. Então, ele nem precisou fazer o quê? Busca semântica e nem precisou gravar no cache semântico, porque isso já estava na memória. Então, eu não precisei chamar a IA. Agora, o que acontece? Eu vou mandar uma mensagem parecida. Eu preciso cancelar meu plano ao invés de quero cancelar meu plano. Então, vou enviar isso aqui. E o que vai acontecer? Ele vai dar um hit no cache.

**[02:25]** A IA não foi chamada, porém, não foi memória. Ele teve que chamar o banco de dados. Então, ele deu um semantic cache. Ele não precisou gravar no banco de dados, porque ele já tinha achado algo parecido, a similaridade foi de 0.94, e não precisou fazer a chamada para a nossa querida IA nesse momento. Então, por isso que acabou acontecendo isso. Agora, eu vou mandar uma mensagem diferente, sem um candidato bom. Então, a IA vai ter que chamar a IA e salvar isso para a gente. Então, eu coloquei, meu aplicativo está travando ao abrir. Então, quando eu der um send request, o que vai acontecer? conseguiu ter um cache semântico adequado.

**[03:11]** Ele teve que chamar a IA, salvou no banco de dados. Agora, no total, a gente teve duas chamadas para IA e a categoria é Technical Support. Provavelmente, agora, você deu um Send Request. Ele nem vai passar pelo cache semântico, porque a gente já está na memória, o fingerprint foi exatamente o mesmo. Então, se você olhar, agora a gente tem uma visão completa dessas camadas sendo chamadas. E a vantagem de a gente sempre salvar no banco de dados, quando a gente não dá um hit exato nesse caso, é que se alguém fizer alguma pergunta parecida, ele consegue... de forma geral, fazer essa busca semântica e trazer o resultado sem fazer com que a gente tenha que chamar a IA. Então, esses exemplos, galera, que eu acabei dando aí para vocês, de forma geral, eles serviram principalmente para quê?

**[04:02]** Que você consiga entender essas camadas que acabam existindo no meio da história. Cache pode parecer algo básico, de forma geral, para muita gente. Mas, de forma geral, quando a gente trabalha com IA, a gente acaba tendo essas mudanças e isso aí vai ajudando, por isso que eu quis tentar ser o mais detalhado possível, passando passo a passo aqui para vocês.

---

← [Integrando cache semântico no endpoint de tickets](../m05-cache/fc11-m05-a18-integrando-cache-semantico-no-endpoint-de-tickets.md) · [Refazendo exemplo utilizando LangChain](../m05-cache/fc11-m05-a20-refazendo-exemplo-utilizando-langchain.md) →
