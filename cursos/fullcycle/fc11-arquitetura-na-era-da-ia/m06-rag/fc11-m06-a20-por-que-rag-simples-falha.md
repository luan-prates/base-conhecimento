---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 20
titulo: "Por que RAG simples falha"
duracao: "05:47"
status: transcrita
conteudo_id: 18440
video_id: "a771d3fc-b8d7-4b71-bacb-f8316831bb47"
temas: []
---

# Por que RAG simples falha

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Resposta com fontes, recusa e debug](../m06-rag/fc11-m06-a19-resposta-com-fontes-recusa-e-debug.md) · [Melhorando uma busca ruim](../m06-rag/fc11-m06-a21-melhorando-uma-busca-ruim.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente evoluiu no nosso chat com o Reg para retornar... uma resposta, fonte das informações, e a gente também fez um sistema simples de debug para a gente conseguir ver. Isso já colocou a gente num ponto bem melhor do que simplesmente perguntar para o modelo e torcer para ele responder certo. Agora a aplicação busca contexto, monta o prompt, responde com base nos chunks e mostra de onde aquela resposta veio. Mas agora vem uma parte importante. Mesmo com tudo isso funcionando, o Reg ainda pode falhar. E esse seja uma das coisas mais importantes para entender. O Reg funcionar em uma demo não significa que ele está pronto para a produção. Muitas vezes a aplicação responde, mostra a fonte, parece que tudo está certo, mas o problema está escondido em alguma etapa anterior do pipeline.

**[00:50]** O Reg simples costuma seguir aquele fluxo básico. Pega o documento, quebra em chunks, gera embed, salva no banco, busca os chunks mais parecidos, manda para o modelo. E esse fluxo é bom para aprender. Ele é ótimo para a gente construir a primeira... Mas no mundo real, ele começa a mostrar um monte de limite rapidamente. Um primeiro problema é chunk sem contexto. Às vezes o trecho recuperado tem uma frase correta, mas perdeu a informação que explicava aquela frase. Por exemplo, o chunk diz que o tempo de resposta é de 30 minutos, mas não diz se isso vale para o P1 ou para o P2 ou plano enterprise, plano individual ou horário comercial. O modelo recebe um pedaço verdadeiro, mas incompleto. E o pedaço verdadeiro, quando está fora de contexto, pode gerar uma resposta errada.

**[01:37]** Outro problema é que a busca vetorial pode falhar com termos exatos. Embeddings são muito bons para a similaridade semântica. Eles ajudam quando a pergunta usa palavras diferentes, mas tem o mesmo sentido. Só que em muitos sistemas reais existem siglas, códigos, nomes de produto, versões, identificadores e termos bem específicos. Como coisas como P1, SOC2, FC... AI Cloud, versão tal, endpoint X, plano enterprise. Às vezes, uma busca puramente semântica pode não dar o peso correto para esse tipo de termo. Ele entende o assunto em geral, mas perde o detalhe exato. Em Reg, perder o detalhe exato pode mudar a resposta. Também existe o problema de documentos conflitantes.

**[02:24]** Imagina que você tem uma política antiga e uma política nova. As duas estão falando do mesmo assunto. Se o pipeline não usa bem os metadados, a versão, o status, o retrieval pode trazer as duas. Aí o modelo recebe os dois contextos com regras diferentes e tenta montar uma resposta no meio ali daquilo. E o resultado pode parecer até razoável, mas não vai representar necessariamente a regra oficial. Um outro erro comum é o documento antigo vencer o documento novo. Isso acontece porque o banco vetorial não sabe sozinho o que é mais atual, o que está aprovado, o que está válido. Então, ele só sabe calcular a proximidade. Se o documento antigo estiver mais parecido semanticamente com o novo, ele pode trazer essa resposta antes. Por isso, a versão, os estágios e os filtros são muito importantes para trabalhar com confiabilidade.

**[03:14]** E a gente também tem o caso da pergunta ambígua, tá? O usuário pergunta como. Como funciona o suporte do plano da empresa? Só que o plano da empresa pode significar o plano Enterprise, o plano corporativo, contrato customizado ou qualquer outra coisa. Se a aplicação não tiver contexto adicional do usuário ou não fizer uma pergunta de esclarecimento, ele pode buscar o documento errado e responder como se tivesse certo, tá? E também, um outro ponto é que o retrieval pode trazer o contexto certo, mas o modelo não usar direito. Isso acontece, por quê? Porque às vezes o chunk correto está no prompt, mas ele vem junto com outros chunks mais genéricos ou parecidos.

**[03:59]** Então o modelo pode dar mais atenção ao trecho errado, misturar informações ou responder de forma incompleta. Então não basta dizer, o chunk certo apareceu no top key. A pergunta é, ele apareceu em uma posição boa? Ele foi enviado de forma clara? O prompt direcionou bem o uso daquele contexto? E ainda existe um erro mais sutil. A fonte não sustenta a resposta. A aplicação pode mostrar uma fonte, mas aquela fonte só tem a relação com o tema ali, sem realmente provar que aquilo tem uma conclusão da resposta. Então, ou seja, ela tem relação, mas aquela... Fonte, ela não fala assim, olha, a resposta é essa. 1 mais 1 é igual a 2. Então, esse é um cuidado muito importante, porque a fonte não pode ser apenas o documento parecido.

**[04:48]** Ela deve ser o trecho que sustenta aquilo que foi dito. Então, quando a gente fala que um REG simples falha, não é porque o REG é ruim. É porque o REG é um pipeline com várias decisões e cada decisão pode introduzir erro. Pode falhar na ingestão, no chunking. Nos metadados, na busca, na montagem do contexto, na geração, falha no prompt, em tudo quanto é lugar. E é por isso que um debug é tão importante no RAG, porque a gente precisa conseguir olhar para a pergunta original, para os filtros aplicados, para os chunks retornados, para os scores, para o contexto enviado ao modelo e também para a resposta final. Na próxima prática, na parte de prática que a gente vai fazer, a gente vai pegar uma busca ruim de propósito e melhorar esse fluxo. A ideia não é... criar um REG perfeito, mas mostrar como sair de um REG ingênuo e começar a pensar em relevância com o texto do chunk, metadados e busca ali mais controlada, fechou?

---

← [Resposta com fontes, recusa e debug](../m06-rag/fc11-m06-a19-resposta-com-fontes-recusa-e-debug.md) · [Melhorando uma busca ruim](../m06-rag/fc11-m06-a21-melhorando-uma-busca-ruim.md) →
