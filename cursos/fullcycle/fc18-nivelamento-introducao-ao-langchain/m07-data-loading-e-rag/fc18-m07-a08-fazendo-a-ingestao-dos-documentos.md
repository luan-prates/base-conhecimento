---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Data loading e RAG"
aula: 8
titulo: "Fazendo a ingestão dos documentos"
duracao: "04:54"
status: transcrita
conteudo_id: 16553
video_id: "2ff5c22a-1ddc-49fc-a90d-041c6d869ec3"
temas: []
---

# Fazendo a ingestão dos documentos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Data loading e RAG](fc18-m07-data-loading-e-rag.md)

← [Criando Store para o PGVector](../m07-data-loading-e-rag/fc18-m07-a07-criando-store-para-o-pgvector.md) · [Fazendo busca vetorial](../m07-data-loading-e-rag/fc18-m07-a09-fazendo-busca-vetorial.md) →

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior, o que a gente fez no final das contas? Nós conseguimos desenvolver o script. Agora, a gente vai ver se esse script está desenvolvido. Tem uma coisa aqui que já me chamou a atenção logo no início, que ele está aqui dizendo que o LangChain PostgreSQL não está instalado, tá? Então, provavelmente, eu vou ter que instalar isso no requirements.txt. Então, eu vou pedir aqui, inclusive, para o meu cursor me ajudar. Então, eu vou colocar... Instale o... lang.chain.postgres via pip, dê um freeze e jogue no requirements.txt. Vou dar um enter e vamos ver se ele gera o comando. pip install lang.chain.postgres pip freeze e etc. Vamos dar um enter aqui e vamos ver se vai rolar. Vamos ver se foi. Aparentemente foi, galera. Lang.chain.postgres aqui para mim.

**[00:58]** Maravilha! Agora vamos rodar e vamos ver se vai funcionar isso que a gente está fazendo. Então, vamos lá. Vou dar Python 5. Eu tenho que sair dessa pasta, né? Na realidade, eu posso dar só um Python 3, traço IngestionPgVector, vou dar um Enter. E ele já deu uns erros aqui para mim, então. Vamos lá. Ele está falando que não tem o módulo do libpq aqui para mim. Ou seja, ele está sem o driver do PostgreSQL aqui para a gente. Então, vamos pedir aqui para ele nos ajudar de novo. Instale o PsycopG, que é o lib do coisa. Binary, que é melhor. Via pip, dê um freeze e jogue no requirements. pip freeze requirements.txt. Vou dar um Enter.

**[02:09]** Vamos ver se instalou. Em tese, agora, tem que rodar. Vamos lá, galera. Vamos lá. Aparentemente, está rodando. Achou o erro. Vamos lá. Embedding de domain Embeddings. Onde que ele viu Embeddings? Linha 39. Ah, aqui é Embeddings. Prontinho. Vamos lá de novo. Agora tem que ir, hein, galera? Opa! Cara, que coro! ArgumentConnectionString não existe. Bom, você sabe o que é isso, né, galera? É usar a IA saindo, completando as coisas pra gente que normalmente podem estar desatualizadas. Esse que é o negócio, galera. Tem que tomar com a IA por conta disso. Então, vamos lá.

**[03:09]** Vamos ver se ele tem mais algum erro. Store, Add Documents aqui para mim. Ele está dando erro de posicionamento. Na realidade, eu tenho que... Deixe-me colocar aqui Documents. Novamente, a IA trabalhando aqui para mim e me tendendo aos meus erros. Vamos lá, galera. Agora vai. Chegou na última linha porque agora tem que funcionar. Vamos nessa. Oi! Como que a gente consegue ver agora? Eu devo ter uma extensão do Postgres aqui no meu banco de dados, onde eu tenho um pgVector, postgres reg, public tables aqui para mim. Uma table eu tenho aqui com o nome da minha collection, que é gpt5-collection, que foi o que a gente criou.

**[04:07]** E eu tenho o LangChain Embedding, e é aqui que eu queria. Olha só, galera. Então, eu tenho o índice que eu queria do meu ID, o ID da minha Collection, os vetores que eu tenho aqui, o conteúdo do meu documento e os meus metadados no formato de JSON aqui. Beleza? Então, finalmente, galera, a gente conseguiu fazer, com o LengChain, fazer esse enriquecimento? Não, né? A gente fez ele conseguir fazer o load desse documento, desse nosso PDF, dentro do nosso banco de dados vetorial. E daí, o que a gente precisa fazer é fazer uma busca para ver se realmente a gente consegue fazer uma busca dentro desses vetores. Fechou? Então, vamos nessa, porque tem mais coisa para a gente ver.

---

← [Criando Store para o PGVector](../m07-data-loading-e-rag/fc18-m07-a07-criando-store-para-o-pgvector.md) · [Fazendo busca vetorial](../m07-data-loading-e-rag/fc18-m07-a09-fazendo-busca-vetorial.md) →
