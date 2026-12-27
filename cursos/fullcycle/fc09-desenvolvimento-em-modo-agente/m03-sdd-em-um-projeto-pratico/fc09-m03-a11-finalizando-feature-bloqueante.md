---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD em um projeto prático"
aula: 11
titulo: "Finalizando feature bloqueante"
duracao: "04:36"
status: transcrita
conteudo_id: 17789
video_id: "534e7089-19ef-4382-9c04-13223147682a"
temas: []
---

# Finalizando feature bloqueante

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD em um projeto prático](fc09-m03-sdd-em-um-projeto-pratico.md)

← [PR e proximos passos](../m03-sdd-em-um-projeto-pratico/fc09-m03-a10-pr-e-proximos-passos.md) · [Integração entre features](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a01-integracao-entre-features.md) →

## Resumo da plataforma

### Classificação por waves

Features com dependências explícitas não devem ser implementadas apenas por ordem intuitiva; elas precisam ser agrupadas por viabilidade de execução. O uso de waves organiza o backlog em rodadas nas quais cada feature pode ser desenvolvida sem bloquear outra indevidamente. Quando duas features não dependem entre si, elas podem ficar na mesma wave; quando uma exige a base da outra, ela precisa entrar em uma wave posterior. Essa classificação reduz retrabalho e dá previsibilidade ao uso de agentes em paralelo.

### Gráfico de dependências entre features

O gráfico de dependências transforma relações implícitas em estrutura operacional. Em vez de tratar cada item do PRD como isolado, você explicita quais capacidades precisam existir antes que outras façam sentido técnico. Isso evita integrações improvisadas entre partes do sistema e ajuda a construir features que já “conversem” entre si desde a origem. Ainda assim, esse desenho não elimina ajustes posteriores; ele apenas reduz o acoplamento acidental e a necessidade de gambiarra.

### Feature de upload como fundação bloqueante

Retomando o fluxo do produto, a feature de upload funciona como base para várias capacidades posteriores. Sem conseguir enviar um vídeo, não faz sentido implementar cadastro completo do conteúdo, categorização, tags ou processamento com OpenAI e Whisper para transcrição. Nesse caso, a dependência não é organizacional, mas funcional: as features seguintes precisam de um artefato já persistido e disponível no sistema. Por isso, uma feature aparentemente isolada pode se tornar o principal gargalo do roadmap.

### Integração entre features sem remendos

Quando a especificação define corretamente contratos, responsabilidades e ordem de entrega, as features tendem a se integrar com menos atrito. O objetivo não é garantir compatibilidade perfeita em todos os cenários, mas preparar o terreno para que cada entrega futura reutilize a anterior sem remendos estruturais. Essa preparação é especialmente importante em SDD, porque o agente executa melhor quando as fronteiras entre as features já estão claras. A qualidade da integração passa a depender mais do desenho das dependências do que de correções manuais posteriores.

### PRD como instrumento de raciocínio, não como template fixo

O valor do PRD aqui não está em copiar um documento específico, mas em entender a lógica usada para decompor o sistema. O ponto central é modelar precedência, bloqueios e preparação entre features de forma que uma implementação habilite a próxima. Em outras palavras, o PRD serve como mecanismo de raciocínio arquitetural e não apenas como checklist de requisitos. Quando essa lógica está bem construída, fica mais fácil decidir o que pode rodar em paralelo e o que precisa esperar.

### Validação prática da feature de upload

A implementação da feature de upload exige validação além do diff e da revisão de código. Retomando o uso de ferramentas já estabelecidas no capítulo, o teste incluiu interação real com a drop zone e um arquivo de vídeo de amostra disponibilizado para o agente e para testes manuais. Esse tipo de preparo reduz ambiguidade operacional: o agente não precisa inventar insumos de teste nem simular um fluxo incompleto. Em features que manipulam arquivos, fornecer artefatos concretos de entrada é parte da própria especificação executável.

### Fechamento da feature antes da próxima fase

Antes de avançar para desenvolvimento paralelo, a feature concluída precisa ser incorporada à linha principal do projeto. O merge da pull request, a remoção da branch e a sincronização com `main` consolidam a base sobre a qual as próximas waves serão planejadas. Esse fechamento evita que a próxima etapa comece sobre um estado divergente do repositório. Em fluxos com agentes, esse cuidado é ainda mais importante porque o contexto de execução depende fortemente do estado real da branch.

## Transcrição

**[00:00]** Bom, pessoal, voltando aqui, somente para vocês saberem, foi terminado, basicamente, a nossa feature trace, que era para a gente fazer o upload do vídeo. Então, basicamente, o que eu fiz foi pegar, gerar a feature trace e pedir para essa feature trace ser executada. Então, se você olhar aqui, eu tenho a feature trace, vídeo upload, com as especificações, com toda aquela história. Que a gente já viu e que a gente está acostumado, que a gente foi seguindo, tá? Além disso, o que eu fiz, eu já gerei a pull request aqui. Somente para você saber, eu fiz tudo através aqui do Cloud Desktop, nesse nosso caso, tá?

**[00:47]** Mas eu também fiz testes aqui, onde eu mesmo posso fazer o drop na drop zone do vídeo, né? Eu coloquei um vídeo de exemplo para que ele pudesse testar, né? via tools, via internal tools deles, browser tools, ou seja, eu criei uma pastinha aqui chamada Video Sample, onde tem um vídeo de teste aqui, onde ele pode fazer os testes, mas eu também fiz alguns testes aqui para garantir que o vídeo estava sendo feito o upload. Beleza? Agora, o que vai restar aqui para a gente? A primeira coisa que eu vou fazer é entrar e fazer o merge do meu pull request. Vou deletar o branch, vou voltar aqui no meu cursor, vou colocar um git checkout main, vou pedir para ele dar um pull aqui para mim, e basicamente o que vai acontecer vai ser o seguinte, nós vamos entrar em uma nova fase, e nessa nova fase agora a gente vai falar sobre o desenvolvimento paralelo.

**[01:59]** E isso é uma das coisas mais importantes que a gente pode ver da forma como a gente acaba trabalhando e provavelmente é assim que você vai começar a trabalhar daqui para frente ou se é que você já não está trabalhando dessa forma, tá? Então, o que acontece aqui é o seguinte, pessoal. Eu vou novamente botar o nosso PRD para visualização e eu vou voltar, inclusive, para o nosso Scaled Draw. Para mostrar um pouquinho mais de forma profunda como que isso aí acaba funcionando, principalmente pelo relacionamento das features, que foi o que eu falei para você. Somente para você saber, as três features que a gente desenvolveu até agora, todas elas conseguem se falar sem eu ter que ficar fazendo um monte de arranjos e gambiarra para grudar essas features.

**[02:50]** Isso sempre vai funcionar? Provavelmente não. Eventualmente, você sempre vai ter que fazer alguns ajustes. Mas aqui nós temos esse gráfico de dependência das features, tá? Então, feature 1, feature 2, 3, tem a prioridade que ela faz, ou seja, a gente criou no prompt e tem toda uma parte de prioridade, o que ele acha que tem que ser feito primeiro ou não. Mas quando a gente começa a olhar aqui, a gente consegue ver que existe todo um gráfico de dependência, tá? E por isso que eu separei esses gráficos aqui em waves. Waves é... como se fosse rodadas. Então, a Wave 1, eu posso fazer a Feature 1 e Feature 2. Já na Wave 2, eu posso fazer só a Feature 3. Por isso que eu fiz essa Feature 3, sem ficar mostrando aqui para vocês, porque existem muitas Features que dependem da Feature 3, que é exatamente a Feature de Upload. Então, eu não consigo cadastrar um vídeo e fazer o Upload dele, eu não consigo categorizar, eu não consigo fazer Tag, eu não consigo fazer o processamento ali com a...

**[03:48]** com a OpenAI, com o Whisper para ele fazer transcrição e tudo mais. Então, o nosso objetivo agora é eu conseguir explicar para você a lógica desse PRD, mas por que eu estou querendo dizer a lógica desse PRD? Eu não estou dizendo que você vai ter que usar esse PRD. Eu quero que você entenda a lógica de como essa construção de dependências foi gerada ao ponto de fazer com que uma feature deixe a outra saber que ela preparou o terreno para ela, para que isso possa, vamos dizer, fazer esse CRUD, essa integração entre features. Então, no próximo vídeo, eu vou trazer aqui para vocês exatamente como é que isso aí vai funcionar. Vamos nessa!

---

← [PR e proximos passos](../m03-sdd-em-um-projeto-pratico/fc09-m03-a10-pr-e-proximos-passos.md) · [Integração entre features](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a01-integracao-entre-features.md) →
