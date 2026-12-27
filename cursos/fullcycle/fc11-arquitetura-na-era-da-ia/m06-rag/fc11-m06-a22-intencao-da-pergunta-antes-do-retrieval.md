---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 22
titulo: "Intenção da pergunta antes do retrieval"
duracao: "05:04"
status: transcrita
conteudo_id: 18442
video_id: "a4d3660e-9979-4633-a23f-d50959ad2c21"
temas: []
---

# Intenção da pergunta antes do retrieval

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Melhorando uma busca ruim](../m06-rag/fc11-m06-a21-melhorando-uma-busca-ruim.md) · [Demostrando Query Planner](../m06-rag/fc11-m06-a23-demostrando-query-planner.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente melhorou o nosso pipeline para que os chunks carreguem mais contexto, ou seja, ao invés de indexar pedaços soltos do texto, a gente começou a enriquecer cada chunk com as informações do título do documento, o tipo do produto, o plano, a versão e a sessão. Isso ajuda o retrieval porque o embedding passa a representar melhor o significado daquele trecho. Agora a gente vai dar um passo diferente. Até aqui o nosso fluxo está mais ou menos assim. O usuário faz uma pergunta. A aplicação manda essa pergunta e faz a busca vetorial, recupera os chunks mais parecidos, monta o contexto e chama o modelo. Esse fluxo funciona, mas ele ainda parte de uma suposição perigosa, que a pergunta do usuário está pronta para ser usada na busca.

**[00:46]** E muitas vezes não está. O usuário não pergunta pensando em retrieval, o usuário pergunta do jeito dele. Às vezes ele usa uma palavra genérica, às vezes ele usa uma sigla, às vezes ele mistura duas intenções na mesma frase, às vezes ele presume um contexto que só existe na cabeça dele. Por exemplo, se a pessoa pergunta, e se der algum problema grave no enterprise? Para a gente, olhando a base, talvez isso signifique qual é o SLA de incidentes P1 no plano enterprise. Só que essa transformação não acontece automaticamente se a gente simplesmente mandar a pergunta original para o banco vetorial. Então, antes de buscar os chunks, pode existir uma etapa intermediária, entender melhor a intenção da pergunta. Essa etapa não precisa ser algo complexo, não precisa virar um agente, não precisa criar uma arquitetura enorme.

**[01:36]** A ideia é ter um pequeno planejamento da consulta, algo como um query plan. Esse plano pode dizer coisas como, qual é a pergunta normalizada? Qual parece ser a intenção? Que tipo de documento faz sentido buscar? Se existe algum plano mencionado? Se tem algum termo exato importante? Se a pergunta é ambígua? Por exemplo, uma pergunta. Qual é o tempo de resposta para P1 no Enterprise? Poderia gerar um plano simples. Pergunta normalizada. Qual é o SLA de resposta para incidentes P1 no plano Enterprise? Daí ficaria. Tipo de documento? SLA. Plano? Enterprise. Termos exatos, P1 e Enterprise. Precisa de esclarecimento? Não. Então, isso ajuda porque a aplicação passa a buscar melhor.

**[02:24]** Em vez de tratar a pergunta como um texto qualquer, ela começa a usar sinais da própria pergunta para configurar o retrieval. Agora, cuidado com um ponto mega importante. O modelo pode ajudar a interpretar a pergunta, mas ele não deve decidir sozinho o que o usuário pode acessar. Essa separação é fundamental. Se a aplicação tem regras de tenant, produto, status, publicado, visibilidade, permissão, isso precisa vir do sistema. Não é o modelo que decide se pode buscar um documento interno, se é um draft, se é privado ou qualquer coisa desse tipo. O modelo pode sugerir que a pergunta... Parece ser sobre SLA ou sobre billing, mas a autorização e o escopo de acesso são ainda responsabilidade da aplicação. Então, essa camada de intenção não substitui a segurança, ela melhora a busca. Um outro ponto importante é a ambiguidade.

**[03:19]** Às vezes, a melhor resposta não é buscar, é perguntar de volta. Se o usuário diz, como funciona... o suporte no plano da empresa, isso pode significar enterprise, pode significar o plano atual da organização, pode significar uma condição contratual específica. Se a aplicação não tem esse contexto, talvez ela não deveria fingir certeza, ela deveria pedir esclarecimentos. E aí, isso muda a qualidade da experiência. Ao invés de eu recuperar um chunk e gerar uma resposta confiante, o sistema pode dizer, Você quer saber sobre o suporte do plano enterprise ou sobre o plano atual da sua... organização. E isso é uma mudança muito saudável, arquiteturalmente falando. Então, o próximo passo do nosso projeto vai ser criar uma camada simples de planejamento da pergunta.

**[04:08]** A gente vai fazer uma estruturação do output para que o modelo devolva um objeto com campos bem definidos, com uma pergunta normalizada, a intenção, o tipo do documento, o plano, os termos exatos e a necessidade de esclarecimento. Esse plano não vai resolver tudo, mas ele... vai preparar o caminho para as próximas melhorias, por exemplo, com uma busca híbrida, um re-ranking e também, por exemplo, um query rewriting. Então, a mensagem principal aqui é que o RAG, a pergunta do usuário, não precisa ir crua direto para o retrieval. Antes de buscar, a aplicação pode entender melhor a intenção, detectar a ambiguidade e preparar uma consulta mais útil.

**[04:56]** Então, vamos nessa para a gente ver esse query planner simples que a gente vai fazer.

---

← [Melhorando uma busca ruim](../m06-rag/fc11-m06-a21-melhorando-uma-busca-ruim.md) · [Demostrando Query Planner](../m06-rag/fc11-m06-a23-demostrando-query-planner.md) →
