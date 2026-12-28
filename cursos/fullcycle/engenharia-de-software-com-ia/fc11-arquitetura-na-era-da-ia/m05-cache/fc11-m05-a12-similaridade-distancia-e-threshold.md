---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 12
titulo: "Similaridade, distância e threshold"
duracao: "05:27"
status: transcrita
conteudo_id: 18347
video_id: "781cbcb2-391e-4cbd-abfa-97a6f6700263"
temas: []
---

# Similaridade, distância e threshold

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Gerando embeddings de textos](../m05-cache/fc11-m05-a11-gerando-embeddings-de-textos.md) · [Cache semântico não é RAG](../m05-cache/fc11-m05-a13-cache-semantico-nao-e-rag.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente gerou embeddings de alguns textos e viu que o retorno de um modelo de embeddings não é uma resposta numa linguagem natural. Ele retorna um vetor, uma representação numérica daquele texto. Agora a pergunta é, o que a gente faz com esse vetor? E a resposta curta é, a gente compara. Só que essa comparação não é igual a duas strings. Quando eu comparo texto puro, normalmente eu estou perguntando se uma coisa é igual a outra. Quando eu comparo embeddings, eu estou tentando entender a proximidade, ou seja, dois textos podem ser diferentes nas palavras, mas eles podem, vamos dizer assim, ter um significado ali muito próximo. Por exemplo, como eu cancelo a minha assinatura e quero cancelar meu plano?

**[00:48]** Provavelmente não vão gerar embeddings, mas... do que como cancelo minha assinatura e não consigo acessar a minha conta. Isso não quer dizer que o modelo entendeu tudo como um humano entenderia. Quer dizer que dentro daquela representação numérica, esses textos ficaram ali mais próximos. E aí que entram duas ideias, distância e similaridade. A distância tenta responder o quão longe um vetor está do outro. Quanto menor a distância, mais próximos eles estão. Já a similaridade, normalmente, é apresentada no sentido oposto. Quanto maior a similaridade, mais parecidos eles são. Então, dependendo da ferramenta, você pode ver isso de formas diferentes.

**[01:36]** Em algumas APIs ou bancos, você ordena pela menor distância. Em outras, você trabalha com uma pontuação de similaridade maior. O importante é não se prender ao nome da função. O que importa é entender o comportamento. Vamos dizer assim, eu quero encontrar os itens semanticamente mais próximos. Quando a gente usa o PG Vector, por exemplo, uma extensão ali que a gente utiliza junto com o Postgres, a gente vai fazer uma busca ordenando pela distância entre embeddings da nova mensagem e os embeddings que já estão salvos. O banco vai retornar os mais próximos. Só que retornar os mais próximos ainda não significa que a gente deve reutilizar a resposta.

**[02:26]** E esse é o ponto que muita gente erra. Busca por similaridade encontrada, ela encontra candidatos, vamos dizer assim. Ela não toma, de forma geral, aquela decisão final. Se a mensagem nova, quero cancelar meu plano, e o banco encontra uma resposta antiga, como cancela minha assinatura, talvez esse seja um bom candidato para cache semântico. Agora, se a mensagem nova é, quero cancelar minha reunião, pode parecer algum... Pode aparecer, vamos dizer assim, alguma proximidade por conta da palavra cancelar. Mas a intenção é outra. Se a gente reutilizar a resposta errada, o cache virou um bug. E por isso entra o threshold. O que o threshold faz? Ele é um limite mínimo para aceitar aquela similaridade.

**[03:12]** Por exemplo, a aplicação pode dizer, eu só vou considerar cache semântico se a similaridade for maior ou igual a 0.9. Esse número não é mágico, ele depende do domínio, do tipo da resposta, do risco do fluxo e dos testes que você faz. Em alguns cenários pode ser 0.85, ali, sei lá, ele pode ser mais aceitável. Em outros, você talvez só queira aceitar... 0.95 ou mais. E em alguns casos, mesmo com similaridade alta, você ainda prefere chamar IA de novo, porque aquele tipo de decisão é sensível demais para reaproveitar uma resposta anterior. Então a lógica que a gente vai construir não é simplesmente encontrou algo parecido, retorna o cache. A lógica correta é gerar o embedding da mensagem nova, busca por candidatos parecidos, olha a pontuação, aplica o threshold, valida se o contexto do cache ainda é compatível, então só decide se pode reutilizar aquele cache.

**[04:20]** Perceba como o embedding ajuda, mas ele não substitui a arquitetura. Ele melhora a capacidade da aplicação de encontrar coisas parecidas, mas a decisão de reutilizar continua sendo da aplicação. E é a aplicação que sabe... A versão do prompt, a versão das regras, as capacidades do modelo e os riscos daquele fluxo. Então, para fechar essa parte, distância e similaridade são formas de medir proximidade entre embeddings. Threshold é o corte mínimo para decidir se essa proximidade é o suficiente. E cache semântico é o uso disso para tentar evitar uma nova chamada de IA. Mas, sem esquecer que parecido não significa igual. No próximo vídeo, antes de entrar no PG Vector, a gente vai separar bem cache semântico de reg, porque os dois usam embeddings, os dois podem usar busca vetorial, mas a intenção arquitetural é bem diferente. Então, vamos nessa.

---

← [Gerando embeddings de textos](../m05-cache/fc11-m05-a11-gerando-embeddings-de-textos.md) · [Cache semântico não é RAG](../m05-cache/fc11-m05-a13-cache-semantico-nao-e-rag.md) →
