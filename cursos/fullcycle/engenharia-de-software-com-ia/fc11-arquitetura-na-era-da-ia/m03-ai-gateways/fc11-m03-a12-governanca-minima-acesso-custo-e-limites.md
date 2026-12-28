---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 12
titulo: "Governança mínima - acesso, custo e limites"
duracao: "03:41"
status: transcrita
conteudo_id: 18296
video_id: "5b31ed0a-608d-4a95-b997-0dab484da425"
temas: []
---

# Governança mínima - acesso, custo e limites

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [Expondo capacidades, não modelos físicos](../m03-ai-gateways/fc11-m03-a11-expondo-capacidades-nao-modelos-fisicos.md) · [Resiliência - timeout, retry e fallback](../m03-ai-gateways/fc11-m03-a13-resiliencia-timeout-retry-e-fallback.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente falou sobre uma mudança importante. Quando existe uma gateway técnica, a aplicação pode começar a pedir capacidades internas e não necessariamente os modelos físicos dos providers. Agora vem a próxima pergunta. Quem pode usar... cada uma dessas capacidades. Porque quando tudo está espalhado, normalmente cada aplicação resolve isso do seu jeito. Mas quando você começa a criar uma camada de acesso à IA, naturalmente aparece a necessidade de governança. E aqui eu não estou falando de governança no sentido burocrático, eu estou falando de controle básico para o sistema não virar uma bagunça ali em produção. Por exemplo, será que qualquer aplicação pode usar um modelo mais caro? Será que um processo em lote, um batch process, ele pode disparar milhares de chamadas sem limite?

**[00:48]** Será que uma feature experimental pode consumir o mesmo orçamento que uma feature crítica? Será que um usuário pode executar a mesma operação pesada que um usuário interno? e esse tipo de pergunta no final das contas começa a aparecer rápido quando a IA ela deixa de ser um teste e vai virar produto e ela vai para a produção Uma gateway, no final das contas, ajuda porque ela pode criar um ponto onde essas regras começam a ser aplicadas. Você pode ter chaves diferentes para aplicações diferentes, pode ter limites diferentes por ambiente, pode permitir que um serviço acesse apenas um modelo mais barato, você pode separar uma capacidade para um uso interno do que para o uso público, você pode limitar requests, tokens, custo e tudo mais.

**[01:35]** O importante é entender que o custo em IA... Ele é muito diferente de custo em uma API tradicional. Quando a gente chama um modelo, o custo pode variar conforme o modelo escolhido, o tamanho do prompt, o tamanho da resposta, a quantidade de tokens e o volume de chamadas. Então, não basta saber que uma chamada aconteceu. Você precisa saber quem chamou, qual capacidade usou, qual modelo foi usado por trás, quanto que consumiu, qual foi a frequência de uso. Então, isso não é apenas uma preocupação, inclusive, financeira. é também uma questão que afeta diretamente a arquitetura. Porque uma feature sem limite pode consumir cota do provider e afetar outras partes do sistema. Um fluxo mal desenhado pode gerar um custo alto sem agregar valor proporcional.

**[02:23]** Um agente mal controlado pode fazer chamadas demais, uma operação síncrona pode ficar lenta porque ela está usando um modelo muito pesado sem necessidade. Então... Acesso, custo e limite precisam entrar no desenho. Mas aqui tem uma separação importante. Uma gateway pode aplicar limites. Ela pode registrar o uso, pode bloquear chamadas, pode controlar a capacidade. Mas ela não decide sozinha qual limite faz sentido. Essa decisão depende da aplicação, do produto e do risco de cada fluxo. Uma classificação simples, talvez possa usar um modelo barato e ter um limite alto. Uma análise crítica pode ser algo muito mais caro. Então, o grande ponto aqui é, quando você começa a tratar IA como capacidade compartilhada, você precisa controlar acesso, custo, desde o início.

**[03:13]** Então, você não pode travar a evolução, mas também para evitar... que cada aplicação use de um jeito, vamos dizer assim, invisível, e que acabe ficando ali muito difícil de governar. Então, no próximo vídeo, a gente também vai olhar para um outro grupo de mecanismos que normalmente entram nessa camada, que é quando a gente fala de timeout, retry e fallback técnico. Beleza? Então, vamos nessa.

---

← [Expondo capacidades, não modelos físicos](../m03-ai-gateways/fc11-m03-a11-expondo-capacidades-nao-modelos-fisicos.md) · [Resiliência - timeout, retry e fallback](../m03-ai-gateways/fc11-m03-a13-resiliencia-timeout-retry-e-fallback.md) →
