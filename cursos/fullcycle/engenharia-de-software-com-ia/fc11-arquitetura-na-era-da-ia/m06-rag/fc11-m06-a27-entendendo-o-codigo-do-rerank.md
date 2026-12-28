---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 27
titulo: "Entendendo o código do Rerank"
duracao: "04:00"
status: transcrita
conteudo_id: 18447
video_id: "f97fd3b8-a5a2-432a-8b8b-4249c14e522d"
temas: []
---

# Entendendo o código do Rerank

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Aplicando reranking simples nos chunks recuperados](../m06-rag/fc11-m06-a26-aplicando-reranking-simples-nos-chunks-recuperados.md) · [Reranking sem chamar o modelo novamente](../m06-rag/fc11-m06-a28-reranking-sem-chamar-o-modelo-novamente.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente viu a parte de re-rank funcionando. E aqui eu tenho o meu re-rank.py, somente para você ver como é que a gente fez. Se você olhar aqui, eu estou falando que o meu re-rank vai pegar os quatro melhores aqui. E aqui eu tenho o prompt. Você é um retrieval de re-rank, você vai analisar os candidatos, você vai selecionar os... Os top 4 aqui, vai escolher os chunks que ajudam na resposta direta, prefiro os chunks, a gente já leu isso aqui antes. E aqui estão os candidatos que basicamente vêm da busca vetorial. E aqui tem o prompt onde eu grudo o prompt do re-rank, ou seja, eu pego o prompt do sistema, coloco a pergunta do humano, coloco a pergunta normalizada e coloco os termos exatos para montar o prompt aqui para mim.

**[00:49]** E no final das contas, o Rerank Result é simplesmente os chunks IDs que a gente tem para trabalhar. Por quê? Porque ele já tem os chunks no final das contas. Então, se você olhar, ele vai selecionar os documentos por ID para pegar todos esses documentos. Aqui é como eu formo os candidatos. para eu ter os dados que eu queria, para a gente conseguir mostrar e fazer o append, inclusive aqui. Então, basicamente, eu pego o chunk, o source, o title, se tiver sessão, eu pego sessão, versão, que é o que a gente usa para conseguir, inclusive, exibir, certo? E aqui eu estou fazendo o re-rank dos documentos selecionados. Basicamente é, eu vou pegar todos os documentos, certo? E vou chamar, selecione os documentos por ID, passando a lista, baseado nos chunks que eu tenho.

**[01:38]** e pegar somente os quatro que eu queria aqui, o re-rank top N que a gente tinha. E aqui embaixo é somente a informação para a gente ter o debug. No reg chat aqui, o que mudou agora? Antes nós tínhamos o quê? O planner e o answer. Agora a gente tem o re-ranker aqui. E o re-ranker, o que ele vai fazer? Eu tenho o cara que vai fazer o query plan, que nem a gente fez. Aí a gente tem a busca, se não tiver resultados. E agora aqui... eu faço um if se tem re-rank, porque eu coloquei aquele menos menos no re-rank, né? Mas basicamente o que ele faz? Ele pega o prompt, né? Pronto ali, né? E monta aquele prompt baseado nas variáveis que a gente tem. E se tiver show prompt, ele exibe, né? E aí ele dá um invoke aqui. E nesse momento, é o momento que a resposta que eu tenho aqui é a resposta que vem do modelo.

**[02:29]** E aí eu passo esses resultados aqui, né? aqui para dentro, selecionando o quê? Os documentos re-ranqueados. E aí, uma vez que eu tenho os documentos re-ranqueados, o que eu vou fazer? Eu vou pegar o meu prompt, que realmente vai para o modelo agora, que é o prompt de resposta, e montar esse prompt de resposta baseado apenas nos documentos que foram re-ranqueados. Certo? E depois disso, eu exibo para o cliente final. Então, basicamente, é isso que o Rerank faz. Ele coloca uma camada no meio entre esses caras. No próximo vídeo, eu quero falar alguns pontos importantes também sobre o Rerank. Porque se você olhar aqui, eu estou falando especificamente de utilizar o Rerank fazendo uma outra chamada no modelo.

**[03:24]** Então, se você perceber aqui, eu estou fazendo três chamadas no modelo para cada pergunta que alguém fizer. Ou seja, é bastante chamada. Dependendo da situação, vale a pena. Dependendo da situação, pode não valer. Mas o ponto importante é que existem trade-offs e, eventualmente, a gente tem outros tipos de re- -rank que eu queria comentar sobre eles. A gente não vai ficar olhando um por um. De forma geral, mas eu queria apenas comentar pra que você consiga entender um pouco mais como é que esses caras funcionam, pra você não achar que o re-rank é apenas feito chamando o modelo, fechou? Então, vamos nessa.

---

← [Aplicando reranking simples nos chunks recuperados](../m06-rag/fc11-m06-a26-aplicando-reranking-simples-nos-chunks-recuperados.md) · [Reranking sem chamar o modelo novamente](../m06-rag/fc11-m06-a28-reranking-sem-chamar-o-modelo-novamente.md) →
