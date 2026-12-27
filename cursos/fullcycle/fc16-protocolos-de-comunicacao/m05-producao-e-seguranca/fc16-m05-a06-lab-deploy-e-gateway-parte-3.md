---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Produção e Segurança"
aula: 6
titulo: "LAB: Deploy e Gateway parte 3"
duracao: "05:16"
status: transcrita
conteudo_id: 18611
video_id: "801ae5e1-aa40-4b8d-8065-025ad96e665e"
temas: []
---

# LAB: Deploy e Gateway parte 3

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Produção e Segurança](fc16-m05-producao-e-seguranca.md)

← [LAB: Deploy e Gateway parte 2](../m05-producao-e-seguranca/fc16-m05-a05-lab-deploy-e-gateway-parte-2.md) · [Recap & Domínios (M4)](../m05-producao-e-seguranca/fc16-m05-a07-recap-dominios-m4.md) →

## Resumo da plataforma

## Erro operacional por edição no diretório errado
Falha de deploy nem sempre vem de lógica de negócio; às vezes o problema é operacional e banal. Editar o código dentro do diretório de gabarito, em vez do `src`, faz a aplicação subir sem incorporar a mudança esperada, o que produz um diagnóstico enganoso: parece que o código “não funciona”, quando na verdade o artefato executado nunca foi alterado. A correção consiste em aplicar a mudança no diretório que realmente participa do build e subir novamente os serviços. Esse tipo de erro importa porque, em produção, troubleshooting começa confirmando se o binário ou container executado corresponde ao código que se pretendia testar.

## Reproduzir a falha no mesmo cenário de reembolso
Retomando o cenário do reembolso, a validação começa forçando uma execução real da operação, aqui com um pedido 2 no valor de 50 reais. A resposta ao cliente informa apenas que houve erro ao calcular o bônus e que parece existir um problema técnico. Essa resposta é um erro controlado: ela confirma a falha funcional sem expor linha de código, exceção interna ou detalhes de implementação. O objetivo é preservar a experiência e a segurança do cliente enquanto a investigação acontece na camada de observabilidade.

## Navegação no Grafana Explore para localizar o trace
O ponto de entrada para diagnóstico é o menu **Explore** do Grafana, usando o Tempo como fonte de dados de tracing. Se o Tempo não estiver selecionado por padrão, ele precisa ser escolhido manualmente antes da busca; sem isso, a consulta vai para a fonte errada e o trace não aparece. Na aba **Search**, a busca é refinada pelo identificador do serviço e pelo status `Error`, o que reduz o volume de spans e leva direto às execuções com falha. Esse filtro é valioso porque transforma tracing em ferramenta operacional de triagem, não apenas em telemetria passiva.

## Leitura do span de erro e identificação da causa
Depois de localizar o horário compatível com a tentativa de reembolso, o próximo passo é abrir o span correspondente e inspecionar seus atributos. O trace mostra que a falha ocorreu dentro de `emitir_reembolso_bonificado` e registra uma `exception` do tipo `boom`. O valor prático está no `exception stack trace`, que aponta a linha exata e o ponto do fluxo onde a exceção foi lançada. Diagnóstico operacional é isso: sair de um sintoma genérico no cliente e chegar, em segundos, à causa técnica acionável pela engenharia.

## Mensagem limpa para o cliente versus detalhe interno para engenharia
A arquitetura separa deliberadamente duas visões do mesmo incidente. O cliente recebe uma mensagem limpa e limitada, suficiente para saber que a operação falhou, mas insuficiente para revelar código sensível, nomes internos ou estrutura do backend. Já a engenharia acessa o trace completo no Grafana, com exception e stack trace detalhados. Essa divisão reduz vazamento de informação na borda sem sacrificar velocidade de correção no ambiente operacional.

## Teste de tool não autorizada e contenção na borda
Retomando o mesmo ambiente, pedir “listar usuários do sistema” valida outra propriedade: a IA não enxerga tudo o que o backend poderia teoricamente oferecer. A resposta informa que não há ferramenta disponível para essa ação e restringe as capacidades visíveis ao reembolso bonificado, coerente com a allowlist já definida anteriormente no gateway. Esse comportamento demonstra isolamento de borda: a limitação é aplicada antes que a solicitação vire acesso efetivo a uma capacidade interna. Em produção, isso contém exposição acidental e reduz o espaço de ação do agente mesmo quando ele tenta uma operação fora do catálogo publicado.

## Fechamento arquitetural do laboratório
A combinação final é simples e forte: erro controlado para fora, rastreabilidade profunda para dentro e superfície de tools limitada na borda. Quando uma falha ocorre, o cliente não recebe detalhes internos; quando a engenharia investiga, encontra a causa exata no tracing; quando a IA tenta sair do escopo, o gateway bloqueia pela exposição declarada. Essa composição é uma evidência prática de operação segura em produção, porque protege o consumidor, acelera correção e mantém o backend menos exposto.

## Transcrição

**[00:01]** Opa, pessoal. O que aconteceu? Foi simples quanto o seguinte. Você sabe, obviamente, você sabe, né? Eu tenho dentro do meu... Nas pastinhas, eu tenho o gabarito, né? Que é a resposta final. E olha onde é que eu estava colocando o código. Opa. Onde é que eu estava colocando o código? Dentro do gabarito, tá? Óbvio, nunca ia funcionar. Beleza? Então, o que eu fiz? obviamente fui para o lugar certo, mudei dentro do source que é onde que sobe onde que o nosso código sobe de fato tá e subir de novo o doc e o stringlit tá e com isso vamos lá eu vou pedir agora ó emita um reembolso reembolso para para opa o pedido 2 no valor 50 reais.

**[01:21]** Ao tentar emitir o reembolso, o valor do bônus do sistema retornou um erro. Parece um problema técnico. Então, de novo, olha só. Agora, o que a gente vai fazer? Beleza, a gente viu que deu problema. Agora, vamos abrir o Grafana, pessoal? Cara, o Grafana é muito legal. Grafana é muito legal. Vamos abrir o Grafana. E vamos lá, pessoal. Eu vou navegar aqui junto com vocês, tá? No menu lateral esquerdo, a gente vai clicar em Explore, tá? Então, vamos aqui, cara. Vamos aqui. Vamos clicar em Explore. Deixa eu mostrar o menu, né? Ficar mostrando o menu. Vamos clicar em Explore.

**[02:07]** E aqui nós vamos escolher... Aqui não vai estar o tempo por default, tá? Vocês vão colocar o tempo aqui por default. E a gente vai pedir para atualizar. Então, beleza. E na aba Search, pessoal, a gente vai colocar MCP 7. Vamos aqui no Search. Opa, na aba Search, nós vamos colocar o 7, é o MCP 7. E o status, a gente vai pôr de Error. Beleza? E vamos atualizar. Olha só. Então, vamos lá. Vamos ver o horário. 15h27, 15h26. Esse cara aqui. Então, se a gente ver aqui, pessoal, a gente vai ver que existe um... Vamos clicar aqui nele. E vamos ver o que ele está falando aqui.

**[02:56]** Olha só que legal. Aqui está falando o seguinte. Que deu o erro ao emitir reembolso. O evento é uma exception. Do tipo boom. Beleza? Então, olha que legal, pessoal. Isso aqui é observabilidade. Isso aqui é um tracing. Então, de novo, pessoal, olha só. Aqui está indicando que o erro ocorreu exatamente dentro do processo emitir reembolso bonificado, tá? E melhor, como vocês podem ver, pessoal, aqui, o exception stack trace, tá? Aqui do lado, ele vai mostrar tudo bonitinho, pessoal. Olha aqui, ó. Ele vai falar exatamente onde que foi, qual foi a linha e tudo mais, tá?

**[03:43]** Ou seja, a raiz do bug catastrófico foi descoberta em segundos, Não em horas. Ou seja, no Streamlit, Agora vamos fazer um outro teste. Vamos colocar lá, pessoal, Liste o nome dos usuários. Vamos ver aqui. Listar usuários do sistema. Vamos ver o que vai responder. Olha só que legal, pessoal. Olha só. Ele vai falar que a ferramenta disponível que tem é esse cara aqui. Ou seja, ele falou o seguinte. Olha, pessoal, desculpa, Mas eu não tenho acesso a uma ferramenta para listar os usuários do sistema.

**[04:30]** Então, as ferramentas disponíveis no DocMCP que têm Acesso são limitadas a emitir reembolso. E permite emitir o reembolso com bônus financeiro. Agora, vamos lá. Está grande lição de arquitetura esse laboratório. Na nossa borda de ar, Nós protegemos o cliente, que é a LLM, De ver os detalhes internos quando um erro acontece. O Streamlit recebe apenas a falha limpa, Sem vazar código sensível. Mas, simultaneamente, Nós usamos observabilidade no Grafana para registrar o nível De detalhes cirúrgicos com os TechTrace completos. A gente garante que a equipe de engenharia conserte o problema rápido. Ou seja, isolamento de borda e visibilidade total por trás dela, Pessoal. Isso aqui é engenharia de produção, tá? Até mais.

---

← [LAB: Deploy e Gateway parte 2](../m05-producao-e-seguranca/fc16-m05-a05-lab-deploy-e-gateway-parte-2.md) · [Recap & Domínios (M4)](../m05-producao-e-seguranca/fc16-m05-a07-recap-dominios-m4.md) →
