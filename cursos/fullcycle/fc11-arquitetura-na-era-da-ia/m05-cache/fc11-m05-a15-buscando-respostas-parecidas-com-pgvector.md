---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 15
titulo: "Buscando respostas parecidas com pgvector"
duracao: "08:00"
status: transcrita
conteudo_id: 18350
video_id: "1c0a3de7-6520-4a37-afda-b973260cccda"
temas: []
---

# Buscando respostas parecidas com pgvector

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Preparando pgvector e salvando embeddings](../m05-cache/fc11-m05-a14-preparando-pgvector-e-salvando-embeddings.md) · [Threshold e falso positivo no cache semântico](../m05-cache/fc11-m05-a16-threshold-e-falso-positivo-no-cache-semantico.md) →

## Transcrição

**[00:01]** Bom, pessoal, na parte prática anterior, o que a gente fez no final das contas? A gente conseguiu pegar um item e inserir no banco de dados ali. E aí a gente conseguiu, no final das contas, ter esses dados que a gente passou de forma vetorizada no banco. Agora, a gente entra num outro aspecto, que agora a gente vai fazer uma busca no banco de dados para verificar a similaridade e a distância. entre a frase que a gente está passando em relação àquilo que está no banco de dados. Então, se a gente olhar aqui para cá, eu tenho agora uma semente que traça o cache/search. Então, o que a gente vai fazer no final das contas aqui? Primeira coisa, a gente vai pegar o request que a gente recebeu e a gente vai gerar o fingerprint dele.

**[00:52]** Aí, o que a gente vai fazer? A gente vai... pegar esse fingerprint com os dados todos aqui, com o dado normalizado, e a gente vai gerar um embedding disso. Então, nesse momento, eu tenho o embedding que eu acabei de receber na minha request. Não tem nada a ver isso aqui com o banco de dados ainda. E agora, o que eu vou fazer? Eu vou fazer uma busca. Está vendo aqui? Search similar semantic cache items. O que eu vou fazer? Eu vou passar qual é a versão do meu prompt. Qual que são as rules versions, qual que é o model capability, qual que é o embedding que eu acabei de gerar, e qual é o limite. O limite é quantos itens eu quero trazer baseado nessa busca. E por que eu estou passando todas as versões? Porque na hora que eu rodar no banco de dados, eu vou fazer um select aqui. Onde o Prompt Version é isso, onde o Rules Version é isso, onde o Model Capability é isso.

**[01:46]** Então, ele já vai fazer o filtro automático, como se ele fizesse o filtro ali da nossa fingerprint de forma automática, tá? E depois que ele faz essa busca, o que a gente vai fazer? A gente vai trazer aqui, né, todos os caras que eles... foram encontrados e que tiveram, vamos dizer ali, uma distância próxima ao nosso vetor que a gente tem no banco de dados. Então, é basicamente isso que acabou acontecendo. Então, a gente tem a nossa busca semântica. Ele pega o que a gente recebeu, vai no banco de dados, faz uma busca e vê a distância em relação ao vetor que a gente tem. que a gente acabou de gerar em relação ao vetor que a gente está comparando lá no banco de dados.

**[02:34]** E somente para você saber aqui como que eu faço essa busca aqui. Eu tenho aqui no meu arquivo db.py um SQL simples. E somente para você saber, quando eu trabalho com o Wi-Fi... aqui, eu crio como se fosse uma subquery, para que eu não tenha que ficar fazendo a comparação e transformando esse cara no embedding o tempo inteiro. Então, quando eu tenho query embedding, eu consigo reutilizar esses dados do vetor para que eu não precise ficar... utilizando ele para cada item que eu vou fazer a comparação. Então, ele vai fazer o select, trazendo o id, o input text, o texto normalizado, o response, etc. E aqui que tem uma coisa interessante que eu quero que você perceba.

**[03:24]** Eu tenho aqui o embedding e aí eu tenho, se você perceber, esse maior, igual e menor aqui. O que é isso aqui? É a forma de como ele vai buscar lá no banco de dados, verificando a distância de um vetor para o outro, utilizando, vamos dizer, nesse caso, a fórmula no formato de cosseno. Normalmente, a gente tem forma euclidiana por cosseno, por produto, etc. Para texto, normalmente, a gente trabalha com a distância de cosseno. Então, nesse caso, o que acontece aqui? Ele está fazendo e trazendo, basicamente... Esse cara baseado nessa distância. E aqui embaixo, se você perceber, eu tenho um menos esse cara aqui. Ou seja, esse camarada que eu estou trabalhando dessa forma, ele é chamado de distância, onde eu faço a comparação de um vetor com o outro.

**[04:23]** Esse outro cara aqui que eu estou trazendo é um menos a distância. que eu chamo de similaridade, onde nesse caso eu estou pegando o valor arbitrário entre 0 e 1, quanto mais próximo a 1, mais similar ele é. Se ele for idêntico, ele vai ser 1 aí naquele caso. Quer dizer, ou seja, se bater 1, significa que a similaridade desse cara, os vetores são idênticos, logo a gente está falando do mesmo cara. Daí ele vai falar from a tabela, cross, e aí ele vai... verificar entre o prompt version, o rules, o model e etc. E esse cross join que ele faz é para que ele não tenha que ficar rodando vários selects ali ao mesmo tempo em relação, porque ele vai fazer isso a cada registro que ele trazer aqui para a gente.

**[05:11]** Então, e o toPG vector é quando a gente vai, como que se diz? É aquela função helper que a gente tem para ele deixar o vetor adequado para o Postgres para a gente. Então, aqui são os dados que eu estou passando para ele fazer a busca ali no começo. Então, é basicamente isso que ele faz. Eu acho que o ponto importante dessa query é você entender isso. Aqui ele vai verificar a distância. E aqui esse 1 menos, a gente vai atribuir a similaridade entre um cara e outro. Mas uma coisa que é importante você saber, não é porque um vetor tem um nível de similaridade que necessariamente ele vai poder ser utilizado como cache nessa história.

**[06:00]** E aí que a gente não pode confundir as coisas. Não é porque um vetor tem nível de similaridade, ele tem cache. O que a gente está conseguindo agora aqui é ter uma lista de candidatos a possíveis caras... que vão poder ser utilizados como cache. Então, essa que é a ideia. Se eu chegar agora aqui no meu teste .http, eu posso dar aqui um search aqui para a gente. Vamos dar um search. E aqui, olha só o que ele trouxe. Preciso cancelar meu plano. O limite 5, ele trouxe 3 resultados. E o cara que tem a melhor similaridade, ele trouxe de 0.94. E aqui... tal resultado que a gente tem. Então, a query foi, Preciso cancelar meu plano, o texto normalizado, o modelo de embedding, as dimensões, os filtros, onde a gente trabalhou com o prompt, com as rules, com o modelo, quantos caras a gente trouxe, foram três itens, e aqui ele traz item por item.

**[06:54]** Quero cancelar meu plano, aqui a distância que esse cara tem, e a similaridade, e o resultado disso que estava no banco de dados, que é quero cancelar meu plano, cancellation, e a confidence é 0.9. Aqui eu tenho um segundo cara, como cancela minha assinatura. Se você perceber, a similaridade dele já vai mais longe, ele já vai para 0.66, diferente do 0.94, porque eu quero cancelar meu plano, já é muito mais parecido do que o preciso cancelar meu plano do que algo a ver com assinatura. E o de cobrança, ele vai também a 0.46, porque ele está mais longe, tá? Então, eu tenho esses candidatos a serem os meus caches, eu tenho quais são os caras que estão mais similares nesse momento, mas não necessariamente eu decidi que eu vou usar esses caras. Então, nesse momento, esse vídeo foi muito mais pra gente entender essa busca que ele faz no valor que eu entrei, com o valor que tá no banco de dados, onde eu vou ter uma lista de candidatos possíveis pra eu trabalhar com cache.

**[07:57]** Então, vamos nessa.

---

← [Preparando pgvector e salvando embeddings](../m05-cache/fc11-m05-a14-preparando-pgvector-e-salvando-embeddings.md) · [Threshold e falso positivo no cache semântico](../m05-cache/fc11-m05-a16-threshold-e-falso-positivo-no-cache-semantico.md) →
