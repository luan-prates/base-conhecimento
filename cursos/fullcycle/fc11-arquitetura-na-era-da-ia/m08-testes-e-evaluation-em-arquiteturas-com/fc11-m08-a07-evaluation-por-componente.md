---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 7
titulo: "Evaluation por componente"
duracao: "03:10"
status: transcrita
conteudo_id: 18786
video_id: "03892429-6b97-48ae-8e8e-b43f2fffe458"
temas: []
---

# Evaluation por componente

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Testes de contrato](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a06-testes-de-contrato.md) · [Evaluation com componente na prática](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a08-evaluation-com-componente-na-pratica.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente criou testes determinísticos para o contrato do nosso Knowledge Chat. A ideia foi validar coisas objetivas, se a API responde no formato certo, se o Resensor vem coerente, se as fontes aparecem quando deveriam aparecer, se os casos de recusa não trazem fontes e se as perguntas ambíguas seguem o fluxo correto. Agora a gente vai dar um passo além. Até aqui a gente olhou para o comportamento externo da aplicação. O usuário faz a pergunta, a API responde, a gente valida o contrato da resposta. Isso aí é importante, mas ainda não explica onde o sistema errou quando alguma coisa falha. Em sistemas com IA, principalmente em pipelines com várias etapas, essa separação é fundamental. Pensa no nosso Knowledge Chat. Quando uma pergunta entra, ela não vai direto para o modelo final.

**[00:52]** Primeiro passa pelo query planner, depois vem o retrieval, depois pode vir o re -ranking, depois a aplicação monta o contexto e só então... chama o modelo para gerar a resposta. Então, se a resposta final veio ruim, a falha pode ter acontecido em vários lugares. O query planner pode ter entendido a pergunta de forma errada. Por exemplo, a pergunta era sobre SLA, mas ele classificou como política comercial. Nesse caso, os filtros podem levar o retrieval para os documentos errados. Ou o planner pode ter deixado de identificar o plano. A pergunta era sobre o enterprise, mas o plano ficou nulo, por exemplo. Então, a busca... ela ficou mais ampla e pode trazer contextos do starter, do plano pro, do plano enterprise misturado. Então, a gente pode ter a mesma coisa com o retrieval, a gente pode ter isso com o re -ranking e tudo mais, tá?

**[01:46]** Você consegue perceber o problema? Se a gente avalia só a resposta final, a gente sabe que falhou, mas a gente não sabe onde a gente falhou. E é por isso que evaluation... por componente também é importante. Em vez de a gente tratar a aplicação como uma caixa preta, a gente avalia cada parte do pipeline com critérios próprios. No query planner, a gente pode avaliar se ele identificou o dock type esperado. No retrieval, a gente pode avaliar se os documentos aceitos para aquele caso apareceram entre os chunks recuperados. No re -ranking, a gente pode avaliar se os chunks selecionados ainda preservam as fontes. Na geração final, a gente pode avaliar se a resposta respeitou o contexto, trouxe fontes. não inventou nada. Então, cada componente tem a sua responsabilidade. E isso ajuda a gente bastante no dia a dia porque evita conserto no lugar errado.

**[02:34]** Sem essa reparação, o time começa a trocar modelo, mudar prompt final, aumentar o top key ou mexer nos chunkings sem saber se esse era realmente o problema. Então, a mensagem principal dessa aula é evaluation. Boa não avalia apenas o output final. Ela ajuda a localizar a falha dentro da arquitetura. Então, no próximo vídeo, a gente vai começar a seguir com isso nessa linha para que Você consiga ter mais clareza em relação a todos esses pontos. Então, vamos nessa!

---

← [Testes de contrato](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a06-testes-de-contrato.md) · [Evaluation com componente na prática](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a08-evaluation-com-componente-na-pratica.md) →
