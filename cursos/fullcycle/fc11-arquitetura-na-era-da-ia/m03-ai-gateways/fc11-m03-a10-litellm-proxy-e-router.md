---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 10
titulo: "LiteLLM Proxy e Router"
duracao: "03:44"
status: transcrita
conteudo_id: 18294
video_id: "48350273-d6a4-4bf0-b218-3a268444b3d8"
temas: []
---

# LiteLLM Proxy e Router

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [LiteLLM Proxy - Fluxo da requisição](../m03-ai-gateways/fc11-m03-a09-litellm-proxy-fluxo-da-requisicao.md) · [Expondo capacidades, não modelos físicos](../m03-ai-gateways/fc11-m03-a11-expondo-capacidades-nao-modelos-fisicos.md) →

## Transcrição

**[00:01]** Bom pessoal, no vídeo anterior a gente falou mais sobre o proxy do LiteLLM, a gente trouxe algumas características interessantes em relação às keys, a budgets, limites e etc. Mas também existe aí uma peça central no meio de tudo isso que é chamado do router. O router ele... ele é quem decide como aquela chamada vai ser executada. Mas antes de a gente falar dele em detalhe, a gente precisa entender que o LiteLLM separa o que a aplicação pede do que será chamado de verdade. A aplicação pode pedir, sei lá, um nome lógico como, sei lá, chat rápido ou strong chat, o classificador barato, sei lá, classificação, extrator de documento.

**[00:47]** Então, esses nomes não precisam ser o nome real do modelo no provider. Por trás, no arquivo de configuração do proxy, você define quais modelos reais atendem àqueles nomes. Então aqui que entram dois conceitos, model group e deployment. O model group é o nome lógico que a aplicação enxerga. O deployment é a configuração concreta que o LLM, que o LiteLLM usa para chamar um provider real. Por exemplo... Um grupo, sei lá, chat rápido pode apontar para um deployment utilizando o GPT 5.4 ou 5.5. O outro ali pode estar usando o Gemini 3.5 e o outro usando algum outro modelo equivalente. Então, já esse grupo chat forte, ele pode apontar ali para o GPT 5.5.

**[01:38]** Então... Essa separação é mega poderosa, porque a aplicação deixa de conhecer o provider e o modelo físico e ela, no final das contas, ela pede uma capacidade. E quem decide essa execução... É a chamada do gateway. Então, depois que o router, no final das contas, escolhe o deployment, ele chama internamente cada camada de tradução do LiteLLM, envia a requisição para o provider real, recebe a resposta, normaliza o retorno e devolve ali à aplicação. E depois que a resposta volta, ainda tem um pós-processamento. O LiteLLM pode atualizar o uso de tokens, ele pode mudar os custos, as métricas, os logs, o consumo por chave do usuário, tempo e modelo. Então, parte desse processamento pode acontecer de forma assíncrona, inclusive, para não prender toda a requisição ali no banco de dados.

**[02:34]** Então, o fluxo completo fica assim. A aplicação chama o proxy, o proxy valida a chave virtual. aplica o budget e o rate limit, encaminha para o router, esse router escolhe o deployment e o LiteLLM traduz a chamada para o provider, recebe a resposta, normaliza o retorno e registra ali o uso. Então, no próximo vídeo a gente vai entender um pouco mais sobre esses aspectos aí de forma geral. Mas o interessante é você entender que quando você está usando um proxy, eu não preciso saber qual modelo eu vou precisar. Eu preciso saber qual é o tipo de capacidade que eu preciso. Eu preciso de algo que me torne rápido com esforço mediano?

**[03:19]** Então eu posso dar um apelido para aquilo. E quando eu faço a chamada para aquele apelido, vamos dizer, no final das contas ele está me... fazendo um apontamento para um deployment que tem realmente ali as configurações de qual modelo, qual provedor que eu vou utilizar. Isso aí funciona muito bem mesmo na hora que a gente está trabalhando com isso. Beleza?

---

← [LiteLLM Proxy - Fluxo da requisição](../m03-ai-gateways/fc11-m03-a09-litellm-proxy-fluxo-da-requisicao.md) · [Expondo capacidades, não modelos físicos](../m03-ai-gateways/fc11-m03-a11-expondo-capacidades-nao-modelos-fisicos.md) →
