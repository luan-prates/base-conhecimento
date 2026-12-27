---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 16
titulo: "Threshold e falso positivo no cache semântico"
duracao: "07:04"
status: transcrita
conteudo_id: 18351
video_id: "543ab02c-a303-49db-8269-a3b2ab9407c1"
temas: []
---

# Threshold e falso positivo no cache semântico

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Buscando respostas parecidas com pgvector](../m05-cache/fc11-m05-a15-buscando-respostas-parecidas-com-pgvector.md) · [Entendendo a integração do cache semântico no fluxo principal](../m05-cache/fc11-m05-a17-entendendo-a-integracao-do-cache-semantico-no.md) →

## Transcrição

**[00:00]** Bom, pessoal, a gente tinha chegado naquele ponto onde nós conseguimos gerar um dado para gravar no banco de dados, onde a gente consegue fazer uma busca semântica. E agora a nossa ideia é o quê? Nós termos ali o nosso endpoint que ele vai conseguir fazer a nossa busca. E, na realidade, nesse momento, o que acontece? A gente vai verificar... O threshold, o threshold basicamente é a linha de corte onde eu falo que a similaridade ela é tão grande ou tão longe daquilo que eu posso aceitar esse cara como o cache que eu vou utilizar, ou seja, como meu best match, mas a gente tem que tomar cuidado com isso pra gente não ter casos de falso positivo.

**[00:51]** Porque não é porque a gente tem uma distância curta entre um vetor e outro que significa que aquele cara é o cara que a gente vai utilizar. Por isso que quando a gente trabalha com threshold, a gente fala, olha, não é porque esse cara tem uma similaridade X que ele vai ser necessariamente o cara que eu vou usar. Então eu posso, através de um threshold, colocar uma pontuação mínima que eu acho que... eu posso ter de confiança para trabalhar. E aí vai variar muito o nível de risco que você tem. Eventualmente, você pode trabalhar ali com uma pontuação menor ou uma pontuação mais restritiva para evitar falsos positivos, por exemplo. Então, o que acontece aqui? Se você olhar, eu tenho agora aqui uma função chamada Evaluate Best Match.

**[01:42]** Basicamente, o que ela vai fazer? Ela vai verificar se das matches que ela encontrou, ou seja, de todas as buscas que ela encontrou para fazer a busca semântica, ela vai verificar se isso passa pelo nosso threshold, por aquele limite mínimo que eu falei aqui para vocês. Então, ela vai fazer a busca da mesma forma como ela fez, vai trazer o resultado ali para a gente, tudo certinho como a gente sempre acabou fazendo. Mas nós temos uma... uma evaluate best match. Então, ela vai pegar um cara que tem o maior nível de similaridade. Porém, ainda assim, ela vai verificar se esse cara, ele é maior ou igual ao threshold.

**[02:28]** Porque se ele for maior ou igual, eu dou ele como accepted. E se ele está como accepted, eu posso vir a utilizar ele como um cache. Agora, se ele está como rejeitado, significa o quê? Que mesmo dele ter sido similar, a pontuação dele, o threshold dele não chegou no nível que eu queria. Então, eu vou preferir, por exemplo, chamar a IA de novo. Então, essa que é a ideia quando a gente está trabalhando dessa forma, onde a gente consegue verificar. Então, o importante aqui é você ficar ligado com falsos positivos, porque isso vai fazer uma diferença gigantesca. Vamos rodar esse cara aqui para a gente dar uma olhada nesse cara. Vamos aqui. Configuração atual do banco, criar manual do cache semântico.

**[03:18]** Criar outro item manual. Aqui, ativar candidato bom. Vamos, deixa eu achar aqui, similares no cache semântico. Então, primeira coisa, eu vou fazer uma busca similar aqui. Baseado nesse cara, deixa eu adicionar mais itens aqui, na realidade, para ficar um pouquinho melhor. Criar um item manual. Deixa eu olhar aqui. Eu tenho análise, análise. Eu tenho aqui um criar um item manual. Esse cara eu já tenho da assinatura. Deixa eu colocar esse outro cara aqui. E deixa eu colocar esse cara aqui também, só para garantir. Não sei se ele já existe, mas eu quero mais dados aqui no meu banco de dados para trabalhar. Eu vou fazer uma busca de dados similares no que a gente já tinha feito. Ótimo. E aqui eu quero avaliar o candidato bom. Vamos ver. Então, o que eu vou fazer? Eu tenho aqui, preciso cancelar meu plano. Então, eu estou passando que o threshold é de 0.9. Então, quando eu der um enter aqui, o que vai acontecer? Ele vai, preciso cancelar meu plano, o threshold é de 0.9, tive 3 resultados e a decisão foi aceita, porque um dos caras teve a similaridade de 0.94.

**[04:30]** Então, se eu olhar aqui, dos meus candidatos que eu tive, o meu best match foi esse cara aqui. E a similaridade dele foi de quanto? De 0.94. E nesse caso, então... Nesse meu best match, eu estou aceitando esse cara. Dos candidatos, foram esse cara, mais esse cara e mais esse cara aqui. Ou seja, de três possibilidades, um para mim foi o meu best match e desse best match, eu aceitei porque o threshold dele bateu. Se eu chegar aqui, por exemplo, a um caso perigoso, eu vou colocar aqui, vamos ver se esse cara aqui, ver se ele vai ser rejeitado ou não. Olha aqui. Quero cancelar a minha reunião de amanhã. Está vendo que o threshold é 0.9.

**[05:19]** Eu consegui trazer os três resultados, mas a decisão foi rejeitada. Por quê? Porque a minha similaridade era 0.66. Então perceba que o quero cancelar minha é algo muito mais perto do que aquilo que está no banco de dados. Mas quando ele colocou assinatura, isso aí mudou completamente e a... E a similaridade acabou baixando o nível do 0.9. E aí a gente tem esse tipo de coisa. Se eu fizesse e usasse um threshold um pouco menor, deixa eu colocar aqui, um 0.6, o que aconteceria? Ele teria aceitado isso como cache. E aí eu teria o problema que eu não quero ter. que é retornar a resposta errada para o cara. Imagina que eu vou lá e coloco, quero cancelar meu plano, quero cancelar minha reunião, e de repente a resposta que o sistema retorna para mim é, ok, a sua reunião vai ser cancelada, etc, etc. Não tem nada a ver com o plano. E por que isso acontece?

**[06:24]** Por conta que o threshold aqui nesse caso estava muito baixo, e aí quando ele está muito baixo, a chance de eu pegar e ter falso positivo é maior. Então... Essa calibragem aqui é algo extremamente importante e vai depender do contexto que você tiver. Quanto mais crítico é o tipo de pergunta, o tipo de solicitação, mais você tem que ser restritivo para garantir que a similaridade seja muito, muito parecida para que você consiga reutilizar isso. Então isso é muito mais decisão de negócio da aplicação, não existe uma fórmula mágica, o grande ponto é você saber que você tem que lidar com esse tipo de situação. Fechou?

---

← [Buscando respostas parecidas com pgvector](../m05-cache/fc11-m05-a15-buscando-respostas-parecidas-com-pgvector.md) · [Entendendo a integração do cache semântico no fluxo principal](../m05-cache/fc11-m05-a17-entendendo-a-integracao-do-cache-semantico-no.md) →
