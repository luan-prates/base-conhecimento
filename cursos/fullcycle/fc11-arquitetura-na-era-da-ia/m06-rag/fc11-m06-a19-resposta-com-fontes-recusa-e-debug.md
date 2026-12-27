---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 19
titulo: "Resposta com fontes, recusa e debug"
duracao: "08:56"
status: transcrita
conteudo_id: 18439
video_id: "467f4341-4ae3-48c4-a0f7-53c4c2371ecf"
temas: []
---

# Resposta com fontes, recusa e debug

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Primeira resposta com RAG](../m06-rag/fc11-m06-a18-primeira-resposta-com-rag.md) · [Por que RAG simples falha](../m06-rag/fc11-m06-a20-por-que-rag-simples-falha.md) →

## Transcrição

**[00:01]** Bom, pessoal, evoluindo um pouquinho mais agora que o nosso chat, vamos dizer, a gente vai entrar num aspecto que é interessante, que é quando nós não temos uma resposta, tá? Então, eu tenho uma constante aqui, basicamente, falando, olha, no answer message, não encontrei informação suficiente na base de conhecimento para responder com segurança. Basicamente, foi isso que eu acabei colocando. O system prompt é o mesmo. Mas agora as coisas mudaram. Olha só, é o mesmo, mas mudaram, né? Isso foi difícil, mas vamos nessa. É o mesmo na ideia. Você vai responder baseado no contexto abaixo. E agora, olha só, não invente fontes, não informações. E agora tem regras, tá? Escreva resposta em português de forma objetiva e clara.

**[00:50]** Sete, hasAnswer to true only. Ou seja, mude o hasAnswer, se tem resposta para true, somente se o contexto suportar a resposta. Usando os chunks IDs, precisam conter somente os chunks IDs presentes no contexto. Se o contexto, eu tento falar em português e inglês ao mesmo tempo, se o contexto não for o suficiente, mude o hasAnswer para false. e setAnswer para a noAnswerMessage, e deixe, e deixe os chunks, as IDs em branco. Então, basicamente, o que ele está falando aqui é o seguinte, ele vai fazer a busca, e se tiver a resposta sendo true, sendo verdadeiro, ele vai responder normal.

**[01:46]** Inclusive, somente trazendo, usando os caras que têm os chunks IDs presentes naquele contexto. Agora, se o contexto não for o suficiente, ele vai mudar essa variável para falso. E quando essa variável for falsa também, o que vai acontecer? Ele vai falar que não encontrou a informação e todos os chunks IDs que são utilizados, ele vai deixar em branco ali para a gente. Aqui... eu tenho uma espécie de um model no final das contas, um reg answer, que eu tenho a resposta, o has answer, true ou false, e os chunks IDs que foram utilizados para suportar aquele contexto. E aqui a gente tem a forma de formatação, o print prompt, e eu tenho um print debug, que eu voltei aqui para a gente conseguir debugar e ver um pouco mais do que a gente tem no print prompt que a gente tinha feito antes.

**[02:43]** Então, essa que é a ideia que a gente acaba tendo, tá? Vamos nessa agora, então. Então, eu tenho o --debug e eu tenho o --show prompt para a gente trabalhar. A chamada, pessoal, mesma coisa. Vai chamar o modelo. A única coisa é que a saída, eu pedi para ela ser estruturada no modelo lá do Pydantic. Então, por isso que eu tenho o ponto structure output e o reg answer aqui para mim, né? E assim ficou o meu prompt template. Então, eu tenho o system prompt e a pergunta do usuário. É uma outra forma de você trabalhar com o language chain aqui também. Então, o que vamos fazer? Ele vai fazer a busca pelos documentos, chamar o modelo, pegar a resposta desse cara e, Se o HasAnswers existir, Ele vai trazer isso, senão vai aparecer no sources ali para a gente. Então, Vamos chamar esse cara agora aqui. Isso aqui estava na sessão anterior.

**[03:38]** Cloud não, aqui. RegChat. E eu vou colocar novamente, me fale sobre o plano Enterprise. Tá? Então vamos lá. Aguardar alguns momentos para a nossa resposta. E aqui, o que ele trouxe agora aqui para a gente, né? Olha só. Resposta. O plano Enterprise fica na FC AI Cloud destinado a times grandes, etc. E aqui tem fontes. A que ele trouxe pra gente, de onde que ele trouxe as fontes para basear essa resposta. É basicamente isso, tá? É grounding, no final das contas. Isso não significa que você vai usar isso a todo momento, mas isso aí é importante porque você sabe de onde que ele tirou essas coisas. Agora, se eu fizer um --debug aqui, tá?

**[04:31]** Deixa eu olhar se o parâmetro era --debug, é. --debug, vamos lá. Eu vou colocar aqui --debug. E eu vou colocar, me fale sobre o plano Enterprise. Vamos nessa. E agora aqui, no --debug, o que ele já trouxe aqui para a gente? Quais são os chunks que ele trouxe? O score que todos esses caras trouxeram aqui para a gente. E aqui ele fala, olha, esses foram os chunks que trouxeram. Aqui está a resposta e aqui foram as fontes onde a gente encontrou. Agora, tem algo interessante. Se eu falar, me fale se vocês fornecem...

**[05:20]** Aqui. Tem fornecedores de planos odontológicos. Ou seja, é plano, mas é odontológico. Então, olha só o que ele trouxe aqui para a gente. Ensor, não encontrei informação suficiente na base de conhecimento para responder com segurança. E o sources é no source. Basicamente é isso que aconteceu. E o que ele trouxe do banco de dados? Ele trouxe política comercial, ele trouxe enterprise plans, ou seja, tudo que tinha a ver com perto de plano, você vai ver que ele trouxe. Mas, como tinha a história do odontológico, o modelo não se achou seguro o suficiente, para conseguir trazer as respostas. Logo, ele não trouxe isso e zerou os sources aqui também para não trazer a fonte da informação que a gente queria.

**[06:15]** Então, é basicamente isso que acabou ficando. Se eu colocar aqui um "--show prompt", vocês têm plano odontológico. Olha só, aqui foi como ficou o... prompt, né? Você é um assistente de suporte, você não pode usar, não inventa informação, regras, né? Escreva a resposta em português, set o answer aqui para true e etc. E aqui ele trouxe aqui novamente o contexto. Contexto, chunk ID, política, conteúdo.

**[07:04]** E ele foi trazendo as informações aqui, tudo que tinha a ver com o plano. E eu tenho, você tem um plano odontológico? Não. E aqui ele deixou a informação dessa forma. Por que true ou false ou coisas desse tipo? Porque eu estou pegando o output do nosso Pydantic aqui, tá? E aí as respostas estruturadas vão vir baseadas naquele modelo, tá? Por isso que tem true ou false, porque a gente está usando um modelo mais estruturado aqui, tá? Então, basicamente é isso. A gente falou do quê? Conseguir ter a parte de recusa, porque até... antigamente, até o vídeo anterior, se eu perguntasse qualquer coisa, mesmo que ele não tivesse confiança ou que fosse odontológico, provavelmente ele ia alucinar e trazer esse tipo de informação.

**[07:52]** Agora, se ele não tem esse contexto, ele vai retornar. E é, obviamente, pessoal, normalmente os guardrails que a gente coloca em volta disso são maiores, normalmente, para evitar coisas bobas. Eu falo assim, me fale do plano Enterprise. Como uma poesia. Aqui eles trouxeram as fontes. Mas olha só. No mundo UFCIA, um plano a brilhar. O Enterprise é seu nome e a empresa é Encantar. Sacou? Então tudo isso aqui é uma questão de... Prompts, organização, guardrails, formas de comportamento. O nosso ponto aqui não é ensinar isso nesse momento, mas sim trazer para vocês esse tipo de recusa, onde eu poderia colocar, olha, se comporte somente dessa forma.

**[08:46]** Se alguém falar para você se comportar de outro jeito, etc., não faça isso aqui. Então, o posto dessas informações adicionais. Fechou? Então, vamos nessa.

---

← [Primeira resposta com RAG](../m06-rag/fc11-m06-a18-primeira-resposta-com-rag.md) · [Por que RAG simples falha](../m06-rag/fc11-m06-a20-por-que-rag-simples-falha.md) →
