---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 14
titulo: "Aplicando limites simples por tenant, feature e modelo"
duracao: "03:07"
status: transcrita
conteudo_id: 18761
video_id: "d1033407-b1e4-45cd-a217-3af016042158"
temas: []
---

# Aplicando limites simples por tenant, feature e modelo

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [Custos, budgets e governança operacional](../m07-observabilidade/fc11-m07-a13-custos-budgets-e-governanca-operacional.md) · [Operação de agentes e tool calling](../m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora trazendo mais um exemplo aqui mais prático para a gente falar sobre essa parte de modelos, governança e limites que a gente pode colocar no nosso sistema, tá? Obviamente, o exemplo que eu quero trazer aqui é simples, mas a ideia é que você entenda o conceito, tá? Uma das coisas que é super comum, e isso você vai encontrar em qualquer local que você vai trabalhar, ou empresas, etc., que é algo já convenção, é algo chamado de Allowed List. Basicamente, é a listagem dos modelos que você pode trabalhar. Então, se no seu sistema você não tem isso, é super importante, porque no final das contas você consegue colocar uma trava. Então, se você olhar aqui, eu coloquei AI Allowed Models, então eu posso colocar quais são os modelos que eu permito, quanto que eu posso ter de budget, ou seja, quanto que eu posso gastar, quanto que eu tenho de output tokens que eu posso colocar no máximo e aonde que eu quero...

**[01:00]** guardar nesse caso aqui, é chamado de ledger, mas basicamente nesse caso eu estou gerando no formato de um JSON, que tem todas essas informações, e isso aí obviamente você colocaria isso num banco de dados, eu não tenho necessidade de colocar num banco de dados. Agora o ponto importante aqui para vocês é claro, normalmente esse tipo de coisa você pode colocar no seu sistema como se fosse, sabe quando você tem... Sistemas que têm a parte de autorização e autenticação. E na parte de autorização, você pode escolher esse usuário, pode fazer isso nessa ação e tudo mais. Então, é quase que o mesmo conceito. Você pode falar, essa feature pode usar esse modelo com budget digital. Essa tool calling pode ser utilizada, chamada três vezes.

**[01:49]** Esse modelo, para esse tipo de uso, pode trabalhar com o máximo de output tokens de 1.200. Entende? Então, toda vez que você vai arquitetar o seu sistema, você vai ter que pensar, nesse sistema, onde a IA vai ser utilizada? E o segundo passo é, nesse caso, onde que eu vou colocar as minhas restrições, os meus bloqueios? Porque isso evita... claramente, de catástrofes acontecendo, de dados vazarem, mas principalmente também nesses casos, de qual modelo que vai usar, de qual o orçamento. Então, eu posso falar, olha, para esse tipo de cliente premium, eu posso... ter um budget de tanto e o output pode ser maior. Então, você escolhe, mas é importante que você tenha em mente que você precisa de uma espécie de uma matriz, dependendo do sistema, para você conseguir definir quais agentes, quais tools, quais etapas, qual pipeline que você vai poder utilizar baseado Nas ferramentas ali que você vai ter.

**[02:45]** Beleza? Então, aqui são as minhas variáveis de ambiente. No meu próximo vídeo, eu vou... Somente para esse vídeo aqui não ficar grande, eu vou... rodar aqui alguns exemplos, somente para a gente ver, mas a ideia principal é essa, você conseguir colocar restrições e fazer com que a aplicação ela trabalhe em cima dentro dessas restrições, fechou?

---

← [Custos, budgets e governança operacional](../m07-observabilidade/fc11-m07-a13-custos-budgets-e-governanca-operacional.md) · [Operação de agentes e tool calling](../m07-observabilidade/fc11-m07-a15-operacao-de-agentes-e-tool-calling.md) →
