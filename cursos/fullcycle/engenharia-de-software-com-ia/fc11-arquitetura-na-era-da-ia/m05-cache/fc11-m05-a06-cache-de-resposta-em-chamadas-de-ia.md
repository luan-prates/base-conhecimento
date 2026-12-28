---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 6
titulo: "Cache de resposta em chamadas de IA"
duracao: "03:57"
status: transcrita
conteudo_id: 18340
video_id: "66450b3a-e01c-41d3-8a8f-562b1372fd26"
temas: []
---

# Cache de resposta em chamadas de IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Analisador sem cache](../m05-cache/fc11-m05-a05-analisador-sem-cache.md) · [Cache exato com cache-aside](../m05-cache/fc11-m05-a07-cache-exato-com-cache-aside.md) →

## Transcrição

**[00:01]** Bom pessoal, no vídeo anterior a gente viu o analisador de tickets funcionando ainda sem cache, cada requisição, mesmo que a mensagem fosse igual, a aplicação chamava a IA novamente. Isso foi importante porque agora a gente tem uma base, a gente sabe como é que o fluxo se comporta quando não existe nenhuma otimização no meio. Agora a gente vai dar o primeiro passo real de cache nesse projeto, que é o cache de resposta. A ideia aqui é simples. Mas tem um detalhe aí bem importante. A gente não está cacheando qualquer coisa interna do modelo. A gente não está cacheando token, embedding, contexto ou pedaço de prompt. Isso a gente vai ver mais para frente. Nesse momento, a gente está cacheando o resultado final da chamada.

**[00:47]** No nosso caso, o resultado é a classificação do ticket. A aplicação recebe uma mensagem. Chama o modelo e o modelo retorna algo como categoria, confiança e motivo. Se uma próxima requisição chegar com a mesma mensagem, dentro das mesmas condições, talvez a aplicação não precise chamar o modelo novamente. Ela pode devolver a resposta que já foi calculada antes. E esse é o cache da resposta. E aqui vale perceber uma coisa. Em aplicações com IA, a resposta final normalmente custa mais caro do que parece. Ela envolve montar o prompt, enviar o provedor, esperar a inferência, consumir tokens, lidar com rede, timeout, retry, rate limit e depois validar se o retorno veio no formato esperado.

**[01:35]** Quando a gente retorna uma resposta do cache, a gente está pulando todo esse caminho. Então, no nosso endpoint, o fluxo começa a mudar. Antes era a requisição chega, a aplicação chama IA e devolve a resposta. Agora ela passa a ser a requisição chega, a aplicação gera uma chave de cache, procura se já existe uma resposta e só chama a IA se não encontrar nada válido. Se encontrar, a resposta vem do cache. Se não encontrar, chama o modelo, salva o resultado e devolve. Só que a parte mais importante aqui não é o mecanismo, tá? É o critério. Porque a pergunta não é apenas eu tenho algo salvo. A pergunta é... O que está salvo ainda representa corretamente essa requisição? Então, nessa primeira versão, a gente vai começar de forma simples.

**[02:22]** A gente vai usar uma chave baseada na mensagem normalizada. Por exemplo, remover os espaços extras, deixar o texto num formato previsível e usar isso como base para procurar no cache. Isso já vai ser o suficiente para demonstrar o primeiro ganho. Duas chamadas iguais não precisam chamar a IA duas vezes. Mas isso ainda... Não é o desenho completo. Se amanhã o prompt mudar, uma resposta antiga não pode representar o mesmo comportamento atual da aplicação. Então, se a regra de classificação mudar, a resposta antiga também pode ficar inválida. Se eu mudar um modelo mais simples, um modelo mais robusto, talvez eu também acabe tendo resultados misturados. E é por isso que, depois dessa primeira prática, a gente vai evoluir para fingerprint.

**[03:10]** A chave, sim, de cache vai começar a considerar a versão do prompt, versões de regras e etc. Então, nessa etapa, o objetivo é bem direto. A gente vai fazer o nosso endpoint, chamar a IA, quando a mesma mensagem já foi analisada antes. Fechou? E esse é o comportamento que a gente espera enxergar agora, logo no nosso próximo vídeo. E no nosso próximo vídeo prático, inclusive, a gente vai implementar isso no projeto, ainda sem banco, sem Redis, sem Embedding, sem PG Vector, só o primeiro cache exato em memória para deixar o fluxo claro antes de evoluir para qualquer solução um pouco mais completa. Beleza?

---

← [Analisador sem cache](../m05-cache/fc11-m05-a05-analisador-sem-cache.md) · [Cache exato com cache-aside](../m05-cache/fc11-m05-a07-cache-exato-com-cache-aside.md) →
