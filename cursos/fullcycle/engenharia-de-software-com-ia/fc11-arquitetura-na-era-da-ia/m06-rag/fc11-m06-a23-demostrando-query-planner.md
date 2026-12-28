---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 23
titulo: "Demostrando Query Planner"
duracao: "10:12"
status: transcrita
conteudo_id: 18443
video_id: "70a4abf6-c5e0-41d7-80ea-b2a042792dad"
temas: []
---

# Demostrando Query Planner

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Intenção da pergunta antes do retrieval](../m06-rag/fc11-m06-a22-intencao-da-pergunta-antes-do-retrieval.md) · [Entendendo o Código do Query Planner](../m06-rag/fc11-m06-a24-entendendo-o-codigo-do-query-planner.md) →

## Transcrição

**[00:00]** Bom, pessoal, o que a gente estava falando, então, é que o grande ponto em relação a um RAG é que a gente tem que conseguir trazer as informações úteis. A gente tem que evitar trazer o ruído. Uma das formas importantes aqui é entender a intenção do usuário para que nós consigamos fazer um planejamento, vamos dizer assim, e trazer e mandar as informações corretas para que a busca seja feita da melhor forma possível. da forma mais aproveitável possível. E por isso que utilizar os filtros certos ajudam, por isso que reescrever a pergunta do usuário baseada na intenção dele ajuda. Então, existem diversas coisas que podem fazer com que a resposta venha sem ruído.

**[00:47]** Eu tenho aqui um exemplo muito claro. Antes de a gente entrar no chat e falar sobre o Query Planner, que é a grande, entre aspas, estrela dessa aula, vamos dizer assim, tá? O que acontece é o seguinte, eu tenho um exemplo aqui, tá? Que eu vou fazer uma busca, perceba que eu estou no Retrieve, não estou nem usando o chat, tá? Onde eu pergunto, quais são as janelas de manutenção? E eu estou falando que o tipo de documento é um documento da empresa e o top K, né? Ou seja, a... O recall dele aqui vai ser três, ou seja, vai trazer três documentos. Então, o que vai acontecer aqui, se a gente olhar? Esses três documentos que vieram, se você perceber, são informações da empresa, o atendimento e o financeiro, que funcionam de segunda a sexta. Informações da empresa, consolidação de plataformas, relatórios de conformidade, foco em manutenção.

**[01:38]** E o outro documento, informações da empresa, ajudar o time de engenharia. Cara, isso não tem nada a ver, essa resposta, com janela de manutenção. E por que isso acontece? Porque a pergunta que eu fiz foi certa, mas o tipo de documento que ele pegou foi errado. Se eu colocar o documento aqui que é SLA, agora minha resposta já vai ser diferente. Tempo de resposta, tempo de contorno, tempo de resolução. Então aqui... As minhas respostas já têm a ver com a pergunta em relação à janela de manutenção. Manutenção programada, são comunicados com antecedência, ou seja, ele está trazendo a resposta. O grande ponto aqui é que quando o usuário faz uma pergunta, o ponto é, como que eu vou entender qual tipo de documento ele está falando?

**[02:27]** Como que eu vou conseguir evitar que venha esse monte de ruído que a gente acabou... trabalhando ali, tá? Então, por conta disso, o que a gente fez? Eu vou mostrar primeiro, depois a gente fala de código, tá? Porque daí vai ficar mais fácil de a gente entender. O que vai acontecer aqui vai ser o seguinte. Eu vou usar aqui pra gente o nosso Python, menos m, app.reg, chat, menos menos debug. O debug vai ajudar a gente aqui. O que acontece é o seguinte. Se eu perguntar assim, por exemplo, e se der problema grave no enterprise? Certo? Então, aqui está a minha pergunta.

**[03:15]** O que vai acontecer agora aqui? Vamos lá. Vou subir aqui porque no debug eu estou trazendo um monte de coisa aqui para você ver. Vamos lá. Então, olha. Antes de eu consultar banco de dados ou fazer qualquer coisa, eu estou passando para uma etapa de planejamento dessa pergunta que o usuário fez. Então, o que ele fez aqui? Olha só que interessante. Ele reescreveu a pergunta chamada O que acontece se ocorrer um problema grave no plano enterprise? Doctypes aqui. SLA e plan. Porque, pelo jeito, ele está buscando documentos que ele pode achar que podem estar em documentos de plano e documentos que podem estar em relação à SLA.

**[04:02]** Qual tipo de plano isso significa? É um enterprise. Quais termos exatos que eu posso utilizar para uma busca? Problema grave e enterprise, certo? Preciso de clarificação? Falso. Eu fiquei com alguma dúvida em relação a essa pergunta. Será que o modelo consegue responder com essa pergunta? E a search query, no final das contas, vai ser o quê? O que acontece se ocorrer um problema grave no plano enterprise? Problema grave enterprise. Então, se você perceber, eu trouxe a pergunta e mais aqui também os termos exatos aqui para a busca. Quais são os filtros que eu utilizei? O Tenant é FCIA, o produto é FCIA Cloud, o status está publicado, o Doctype é SLA ou plano, e o plano é Enterprise ou todos os outros aqui, de forma geral, mas ele vai focar aqui no Enterprise.

**[05:03]** Então, se você perceber, esse cara aqui, no final das contas, é uma classe, um Pidentic Class que vai ser nutrido. Baseado numa chamada que a gente vai fazer no modelo, com uma instrução de prompt, para ele preencher essas perguntas. Qual vai ser a pergunta normalizada? Quais são os tipos de documento? Qual é o plano? Quais são os termos exatos? Precisa de clarificação? Então, isso aqui é uma coisa. Uma vez que ele tem esse plano, o que vai acontecer? A pergunta vai parar no prompt, certo? Trazendo apenas os documentos agora que fazem sentido. Plano Enterprise, do tipo plan, aqui para a gente. Plano Enterprise, perguntas frequentes, provavelmente session, governança de dados.

**[05:51]** Então, aqui, se você começa a perceber, ele já vai começar a trazer as perguntas referentes àsquelas informações que ele achou mais relevante. E aqui está a pergunta, no plano Enterprise, para problemas críticos P1, o suporte 24 por 7, e respondeu aqui. E aqui está a source que ele utilizou. Ele nem trouxe a de outra opção, como, sei lá, de SLA, mas eu também trouxe poucos chunks, né? Eu poderia ter pedido para, em vez de trazer cinco opções, poderia ter trazido dez. Mas a grande questão aqui, que eu quero que você perceba, é esse planejamento extra que foi feito, tá? Antes de mandar a pergunta, porque agora as coisas ficam um pouco mais fáceis. Olha só que interessante agora aqui. Se eu perguntar assim, como funciona o suporte no plano da empresa.

**[06:47]** Olha só o que ele responde. Você poderia especificar qual plano da empresa se refere? Starter, Pro ou Enterprise? O que aconteceu aqui? A pergunta ficou assim, como funciona o suporte do plano na empresa específica? E aqui os Doctypes, como SLA e Plano. Qual é o plano? Eu não sei o plano, então o plano veio como None aqui. Quais termos exatos? Suporte. Precisa de clarificação? Sim. Por quê? Porque essa pergunta é ambígua, eu não sei de qual plano o cara está falando. E aí o search query fica, como funciona o suporte no plano da empresa específica? Por que ele colocou específico aqui? Porque o plano que eu trouxe foi muito abrangente, então eu quero trazer especificamente. E aí, aqui são os filtros que eu acabei utilizando aqui nesse caso.

**[07:37]** Então a resposta... Como o needs clarification é true, vai ser, você poderia especificar qual plano da empresa você se refere? Por que falou especificar? Porque na pergunta eu reescrevi como específico, porque eu preciso saber qual é o documento. E aí, como ele sabe os tipos de plano que eu tenho, ele trouxe aqui para mim as informações. E aí eu posso colocar, ah, o plano Enterprise. E aí ele traz as respostas. Eu posso perguntar aqui também, sei lá, O que acontece se eu ultrapassar a cota de ingestão? Olha só o que vai acontecer aqui agora. Vamos lá.

**[08:28]** Se você olhar o nosso planner, vamos aqui para cima. Olha o que ele trouxe. O que acontece se eu ultrapassar a cota de ingestão? Olha como ele trouxe aqui para a gente. O que acontece se eu ultrapassar a cota de ingestão no FCIA? A AI. Docs. Pode ser produto, pode ser pólise, pode ser plano. Qual plano? Não sabe, não fala qual plano específico. Precisa de clarificação? Não, porque tem uma cota de ingestão e ultrapassar. E a busca vai ser o que acontece se eu ultrapassar a cota de ingestão no FCA. E aqui ele vai trazer os chunks e depois vai gerar a resposta e vai trazer de quais os documentos. que ele trouxe essa opção. Então, esse tipo de coisa é algo importante. Se eu perguntar, Sei lá, qual a capital da França, ele vai colocar, Não encontrei informação suficiente na base de conhecimento para responder com segurança.

**[09:27]** E o que acontece no final das contas aqui? Ele vai fazer uma query falando qual é a capital da França. Ele não mudou nada. Tem algum tipo de documento? Não. Tem algum plano? Não. Temos... Exato, capital França. Precisa de clarificação? Falso. Qual é a capital da França? Capital França. Tipo assim, ele vai buscar nos documentos e não vai achar nada, Então ele não trouxe um nível de confiança para responder. Então, Isso aqui é o funcionamento da ideia desse cara. No próximo vídeo eu vou mostrar um pouco de código aqui para vocês de como isso foi feito, Mas lembre-se, O ponto que eu quero mais trazer aqui para você é que você entenda a ideia, Porque o código aí vai ser muito específico para cada tipo de sistema que você está desenvolvendo, Tá? Então, vamos nessa!

---

← [Intenção da pergunta antes do retrieval](../m06-rag/fc11-m06-a22-intencao-da-pergunta-antes-do-retrieval.md) · [Entendendo o Código do Query Planner](../m06-rag/fc11-m06-a24-entendendo-o-codigo-do-query-planner.md) →
