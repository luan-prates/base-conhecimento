---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 17
titulo: "Entendendo a integração do cache semântico no fluxo principal"
duracao: "04:02"
status: transcrita
conteudo_id: 18352
video_id: "1a675086-0cdf-47cd-b7b6-d38c66f8a13f"
temas: []
---

# Entendendo a integração do cache semântico no fluxo principal

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Threshold e falso positivo no cache semântico](../m05-cache/fc11-m05-a16-threshold-e-falso-positivo-no-cache-semantico.md) · [Integrando cache semântico no endpoint de tickets](../m05-cache/fc11-m05-a18-integrando-cache-semantico-no-endpoint-de-tickets.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente viu como avaliar os candidatos do cache semântico utilizando o Threshold. A aplicação já conseguia pegar uma nova mensagem, gerar um embedding, buscar respostas parecidas no PG Vector e dizer se o melhor candidato passava ou não com um corte mínimo de similaridade. Agora... Antes de partir para o código da nossa próxima aula, vamos dizer assim, eu quero organizar o fluxo completo que a gente vai implementar, porque essa parte pode ficar um pouco confusa se a gente olhar direto para o código. Até agora, o cache semântico estava separado do endpoint principal. A gente tinha endpoints próprios para criar itens manualmente, buscar similares e avaliar os candidatos que a gente tem.

**[00:48]** Então, isso foi de propósito, apenas para exemplificar. Primeiro, a gente queria entender cada peça isolada, gerar o embedding, salvar no PG Vector, buscar por similaridade e aplicar o threshold. Ver falso positivo, caso a gente tenha essas mudanças, esses números do threshold. Só que agora as peças vão começar a entrar no fluxo real do nosso analisador de tickets. Por quê? O endpoint principal continua sendo o mesmo. barra tickets, barra analyze. A diferença é que agora ele não vai mais pensar só no cache exato e na IA. Ele vai ter uma etapa intermediária. O fluxo passa a ser assim. Primeiro, a aplicação tenta o cache exato em memória.

**[01:34]** Se a mensagem já foi enviada antes com o mesmo fingerprint, a resposta vem do cache exato e acabou. A aplicação não precisa mais gerar embedding, ela não precisa consultar o PG Vector, ela não precisa chamar IA. Se não houver cache exato, aí sim a aplicação tenta o cache semântico. Nesse momento, ela gera o embedding da nova mensagem, consulta o PG Vector, busca candidatos parecidos, aplica o threshold e decide se algum resultado é seguro o suficiente para ser reaproveitado. Se encontrar um candidato bom, a resposta vem do cache semântico, ou seja, a aplicação reutiliza a resposta que já estava no banco. Nesse caso, o modelo de chat também não é chamado.

**[02:22]** Isso é importante por quê? Porque o embedding é gerado para buscar, mas a IA que classifica o ticket não roda de novo. Agora, se não houver candidato, ou se o melhor candidato estiver abaixo do threshold, aí a aplicação segue o fluxo normal e chama IA. Essa resposta vai continuar sendo salva no cache exato, em memória, já como que isso acontece antes. Mas tem um detalhe importante. Nessa prática, a gente ainda não vai salvar automaticamente esse novo resultado no PG Vector. Esse fechamento do ciclo vai ficar para o próximo vídeo, para a parte seguinte, que é como a gente consegue integrar a leitura do cache semântico no fluxo principal e a escrita automática, então ela vem depois. Então, para deixar bem claro, o que a gente vai implementar agora é isso, cache exato primeiro, cache semântico depois e IA por último.

**[03:22]** O que a gente não vai implementar agora... A gente não vai fazer RAG, não vai buscar documentos, a gente não vai fazer chunking, a gente não vai fazer re-ranking. Por enquanto, o objetivo é só um. Quando o cache exato não resolver, a aplicação deve verificar se existe uma resposta semanticamente parecida no PG Vector antes de chamar IA. Isso ajuda a gente a enxergar essas diferenças. Então, vamos seguir nessa pegada. Porque vai ajudar bastante a forma de como que você vai ver a aplicação de forma geral. Então, vamos nessa!

---

← [Threshold e falso positivo no cache semântico](../m05-cache/fc11-m05-a16-threshold-e-falso-positivo-no-cache-semantico.md) · [Integrando cache semântico no endpoint de tickets](../m05-cache/fc11-m05-a18-integrando-cache-semantico-no-endpoint-de-tickets.md) →
