---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD em um projeto prático"
aula: 10
titulo: "PR e proximos passos"
duracao: "04:22"
status: transcrita
conteudo_id: 17788
video_id: "59e2eb0e-b6bb-4f8e-bc9e-f1e4531628a9"
temas: []
---

# PR e proximos passos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD em um projeto prático](fc09-m03-sdd-em-um-projeto-pratico.md)

← [Agentes com Cursor](../m03-sdd-em-um-projeto-pratico/fc09-m03-a09-agentes-com-cursor.md) · [Finalizando feature bloqueante](../m03-sdd-em-um-projeto-pratico/fc09-m03-a11-finalizando-feature-bloqueante.md) →

## Resumo da plataforma

### Fechamento seguro da feature antes de avançar
Encerrar uma feature não é apenas fazer merge da PR. O fluxo correto inclui confirmar o estado da branch principal com `git checkout main` e `git pull`, além de remover apenas a branch local específica que já foi integrada. Esse cuidado evita apagar branches ainda úteis, especialmente quando existem outras linhas de trabalho abertas no repositório. Em ambientes com agentes, comandos vagos para deletar branches aumentam o risco operacional porque o agente pode interpretar a instrução de forma ampla demais.

### Estado da sessão e rastreabilidade de validação
Retomando o uso de test plan e sessões de agente já vistos antes, o histórico de validação pode ficar inconsistente quando a sessão é limpa ou trocada. Nesse caso, o sistema pode indicar que nenhum teste foi executado, mesmo que uma execução anterior tenha ocorrido em outra sessão. Isso não invalida o trabalho feito, mas mostra que a rastreabilidade depende do contexto ativo da sessão e não apenas do estado do código. Por isso, evidências de teste precisam ser preservadas de forma observável na PR ou em artefatos persistentes.

### Remoção de artefatos gerados fora do objetivo
Nem todo código ou estrutura criada pelo agente deve ser mantido. A pasta `e2e` gerada automaticamente com testes Playwright foi removida porque não fazia parte do objetivo imediato da etapa. Essa decisão reforça que o agente pode propor caminhos tecnicamente plausíveis, mas o critério de permanência continua sendo o alinhamento com o plano da feature. Em SDD, especificação e escopo valem mais do que iniciativa não solicitada do agente.

### Feature 3 como ponto de transição arquitetural
A feature 3, `video upload`, não aparece apenas como mais uma entrega sequencial. Ela funciona como pré-requisito para uma etapa posterior em que múltiplas frentes poderão avançar em paralelo. Quando uma feature tem dependências estruturais para outras, implementá-la isoladamente reduz bloqueios e prepara o repositório para paralelismo real. O ganho não está só na entrega da funcionalidade, mas na liberação de uma nova topologia de trabalho.

### Desenvolvimento paralelo orientado por dependências
Lembra do fluxo sequencial adotado nas primeiras features. Aqui o avanço está em identificar o momento em que o grafo de dependências permite executar itens simultaneamente, citado como `Wave 3`. Em vez de continuar tratando todo o backlog como uma fila linear, o projeto passa a explorar independência entre features para distribuir implementação em paralelo. SDD ajuda nesse ponto porque a especificação explicita dependências, fronteiras e critérios suficientes para cada frente evoluir com menos ambiguidade.

### Uso do agente para acelerar etapas intermediárias
Nem toda feature precisa ser acompanhada passo a passo quando o objetivo principal é destravar a próxima fase do projeto. Pedir ao agente que implemente a feature 3 até deixá-la pronta é uma escolha de throughput: reduz o tempo gasto com observação manual e concentra atenção humana na mudança de estratégia do projeto. Isso faz sentido quando a feature é necessária como fundação para ondas paralelas de desenvolvimento. O foco deixa de ser a execução detalhada de uma única entrega e passa a ser a preparação do sistema de trabalho.

## Transcrição

**[00:00]** Bom, pessoal, voltando no nosso projeto aqui, olha só, eu vi que o Cursor, Naquela hora, ele criou uma pasta 2E, né? E ele criou vários testes chamando e tentando Fazer a pegada para rodar com o Playwright, Tá? Eu vou apagar esse cara aqui porque não é o meu objetivo. E o que eu vou fazer agora aqui vai ser, eu vou dar um commit, push PR, para Ele subir o... Essas nossas alterações e também pra que a gente consiga fazer o pull request, Jogar isso aí pra mim, Pra gente ir pra nossa terceira feature, tá? Então, Vamos nessa, vamos ver esse cara fazendo isso.

**[00:51]** Bom, ele gerou a nossa pull request aqui. Então, deixa eu pedir pra esse cara abrir. Apareceu. Como na sessão atual que eu estava, né? Eu apaguei a pasta E2Z e ele não tinha rodado aqueles planos de teste, Né? Porque eu mudei de sessão, eu tinha dado um clear. Ele está dizendo que eu não fiz nada no test plan, mas ele tinha rodado, A gente sabe disso. Vou rodar esse cara aqui, Estou dando merge, deletando aqui meu branch, tá? Vou pedir aqui para ele voltar para o git checkout main e Eu vou colocar pedir para ele dar um pull.

**[01:40]** Aqui para mim, já está up to date, Remova o outro branch local. Que perigo escrever dessa forma, né? Se você tiver vários outros branches locais, Que nesse caso é o branch do Authentication System ali para a gente, Né? Então, tomar cuidado com isso aí, mas beleza, Ele deletou e eu só tenho a PR2 com o branch remoto, né? Está lá intacto. Agora, a questão é o seguinte, galera. Terminamos mais uma fase. Agora, O que a gente tem ali no meio de toda essa história aqui, tá? Que é o seguinte. Uma das coisas... Opa, espera um pouquinho.

**[02:28]** A minha pull request que eu fiz e eu pedi pra ele deletar o branch, Deixa eu só ver, eu acho que eu fiz uma besteira. Não, não fiz besteira, não. Era um atualizar aqui, Porque tinha subido a minha especificação. Então, galera, só pra gente entender qual que vai ser o nosso próximo plano aqui. Eu vou fazer a geração, tá? Da feature número 3. E se você olhar a feature número 3, tá? Deixa eu abrir o nosso PRD. Somente pra você entender que pé que a gente tá do nosso projeto aqui. Deixa eu abrir aqui. A gente fez a feature 1, 2. E a gente tem aqui a nossa feature 3, que é o vídeo upload, tá?

**[03:14]** Essa feature é uma das features, obviamente, principais, Porque a gente vai poder fazer o upload ali do nosso vídeo. Deixa eu... Caramba, ela tá... A feature pra caramba aqui. Vamos lá. Aqui as dependências. Aqui que eu queria chegar. Então, o que acontece aqui? Eu fiz a feature 2, fiz a feature 1. Aí eu tenho a feature 3, que ela tem que ser feita isolada. Então, a gente vai... Eu vou desenvolver essa feature aqui, eu não vou ficar gastando tempo, o seu tempo, vendo eu desenvolver uma nova feature. Ou seja, eu vou pegar, vou pedir para ela desenvolver, para essa feature ficar pronta. Porque quando a gente chegar aqui, nessa Wave 3 aqui, a gente vai poder fazer esses caras de forma simultânea. E é esse que é o objetivo que eu queria trazer aqui.

**[04:00]** Para você sair do ponto de desenvolver uma feature, e fazer com que a gente consiga trabalhar em desenvolvimento paralelo, basicamente... ali utilizando a SDD, fechou? Então deixa eu parar o vídeo, fazer a feature número 3, e daí a gente volta aí.

---

← [Agentes com Cursor](../m03-sdd-em-um-projeto-pratico/fc09-m03-a09-agentes-com-cursor.md) · [Finalizando feature bloqueante](../m03-sdd-em-um-projeto-pratico/fc09-m03-a11-finalizando-feature-bloqueante.md) →
