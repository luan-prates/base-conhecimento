---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Kong API Gateway"
aula: 2
titulo: "Subscriptions"
duracao: "05:20"
status: transcrita
conteudo_id: 8280
video_id: "96f9633c-c9ae-4d5c-b3f2-c9b3ec10c178"
temas: []
---

# Subscriptions

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Kong API Gateway](f307-m03-kong-api-gateway.md)

← [kong API Gateway](../m03-kong-api-gateway/f307-m03-a01-kong-api-gateway.md) · [Modelos Deployment](../m03-kong-api-gateway/f307-m03-a03-modelos-deployment.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente viu um pouco sobre o Kong, a PageGate, alguns detalhes da ferramenta. Agora a gente vai entender um pouco da arquitetura também. Agora a gente vai ver um pouco dos modelos de subscrições que o Kong oferece para a gente e como isso vai impactar na utilização da ferramenta. O primeiro ponto importante da gente olhar a subscrição é que se a gente for olhar no Hub de Plugins do Kong, esse site aqui, eu recomendo muito que você dê uma olhada, você vai ver uma labelzinha aqui marcada como Enterprise e Plus. O que isso significa? Significa que você só vai conseguir usar esses plugins se você tiver uma subscrição, se você pagar o Kong. Então todos os plugins que estão denotados com essa ideia de Enterprise e Plus, você só pode usar se você pagar por isso. Tem aqui uma série de plugins open source.

**[01:05]** Então, por exemplo, a gente vê aqui, por exemplo, o plugin de Corsair é open source. O que isso significa? Significa que na versão Community você pode utilizar ele de maneira tranquila, sem nenhum problema, você não vai pagar por isso. Por exemplo, vamos olhar um plugin bastante utilizado aqui, se a gente considerar, o plugin de Hate Limiting. É uma coisa que a gente gostaria, que é uma característica muito importante para a gente ter em um API Gateway. Então, o Hate Limiting é um plugin open source que você pode usar na versão Community. Então, esse é o primeiro ponto sobre o esfeiçamento. Você vai ver aqui o Enterprise e o Plus, você só pode usar se você tiver que pagar.

**[01:51]** Você vai ter que pagar por isso. Então, aqui tem essa página que fala sobre licenciamento. Então, por exemplo, o Enterprise, se a gente olhar aqui, vamos ver uma característica diferente, por exemplo, até em relação ao plugin. Se a gente for olhar aqui, vamos procurar por Hate Limiting, por exemplo. Deixa eu dar uma olhada. Hate Limiting, na versão free, eu tenho o básico, bem basicão, o Hate Limiting. Na Plus eu tenho o standard e na Enterprise eu tenho a advanced, ou seja, eu já posso fazer Hate Limiting usando o cache distribuído, usando o slide window, eu tenho mais características na versão Enterprise. A versão Enterprise, até o momento, eu lembro de dois modelos que você pode utilizar. Você pode utilizar on-premise no seu cloud privado, no seu datacenter, enfim. O Kong é instalado lá e você tem suporte da equipe do Kong, você pode usar os plugins do Kong, Enterprise, você vai ter suporte de todo o Kong, quando acontecer algum da empresa, da Kong Inc. Quando acontecer algum problema, enfim, você pode fazer uma espécie de consultoria com eles. Importante, também tem uma outra versão, uma versão chamada Kong Connect, cujo as instâncias, ou a instalação do Kong API Gateway fica a cargo da Kong, então você usa como as-a-service, uma API Gateway

**[03:36]** as-a-service. Então, aí você também pode usar os plugins pagos, mas você não tem que gerenciar a instalação. Então, esses dois modelos pagos, o Enterprise on-premise e o Enterprise usando o Kong Connect, são os dois modelos que você pode pagar por isso, que você vai pagar por isso. E o modelo free, que é o que a maioria das empresas que eu conheço aqui no Brasil acabam utilizando, esse modelo você não tem suporte do Kong, geralmente você faz perguntas, se você tiver problema vai no fórum do Kong e faz a sua pergunta lá, alguém ali vai poder responder, mas não tem um tempo, não existe um SLA para isso. E a instalação é por você, você tem que gerenciar todo o serviço. Então, são esses dois modelos de licenciamento na Enterprise e free. Enterprise com plugins, versão Connect, que é as-a-service e versão on-premise com os plugins Enterprise. Esses são os modelos que você pode utilizar do Kong API Gateway. E aí, cabe a cada um ver o que mais faz sentido no contexto da sua empresa, ver se o valor é suportável pela empresa, enfim, cada um olha as suas necessidades. No curso, no nosso módulo aqui, a gente vai falar sempre do Kong Community Vision. Então, no próximo vídeo-aula, a gente vai falar um pouco sobre o modelo de deployment do Kong e como a gente tem que entender um pouco da ferramenta antes de colocar a mão na massa.

**[05:18]** Então, até lá pessoal!

---

← [kong API Gateway](../m03-kong-api-gateway/f307-m03-a01-kong-api-gateway.md) · [Modelos Deployment](../m03-kong-api-gateway/f307-m03-a03-modelos-deployment.md) →
