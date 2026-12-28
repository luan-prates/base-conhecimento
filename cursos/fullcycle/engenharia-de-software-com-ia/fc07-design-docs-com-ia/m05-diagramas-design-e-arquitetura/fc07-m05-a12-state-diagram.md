---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Diagramas - Design e Arquitetura"
aula: 12
titulo: "State Diagram"
duracao: "03:27"
status: transcrita
conteudo_id: 17081
video_id: "33da6cff-31ec-4d18-8409-c58b3047c2ab"
temas: []
---

# State Diagram

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Diagramas - Design e Arquitetura](fc07-m05-diagramas-design-e-arquitetura.md)

← [Prática, Class e ER Diagram](../m05-diagramas-design-e-arquitetura/fc07-m05-a11-pratica-class-e-er-diagram.md) · [Gerando diagramas Mermaid com IA](../m05-diagramas-design-e-arquitetura/fc07-m05-a13-gerando-diagramas-mermaid-com-ia.md) →

## Resumo da plataforma

### State diagram e comportamento dependente de estado
State diagram em Mermaid representa os estados possíveis de um sistema e as transições entre eles. Ele é a escolha correta quando o comportamento não depende apenas de uma sequência de passos, mas do status atual em que a entidade se encontra. Isso é típico de workflows, automações e máquinas de estado, nas quais a mesma entrada pode produzir respostas diferentes conforme o estado armazenado.

### Quando usar state diagram em vez de flowchart ou sequence
Retomando os diagramas já vistos, flowchart continua útil para decisões e caminhos alternativos, e sequence para interações ao longo do tempo. O state diagram responde outra pergunta: em que estado o sistema está agora e para quais estados ele pode ir depois. Essa perspectiva é mais adequada quando a regra central é “se estiver neste status, reaja desta forma”.

### Estados e transições no exemplo
O exemplo usa uma cadeia simples de estados para raciocinar sobre limitação de requisições: parado, ativo, limitado, cooling down e bloqueado. Cada nó representa uma condição persistente ou temporária do sistema, e cada seta representa o evento ou condição que autoriza a mudança. O valor do diagrama está em tornar explícito que o sistema não reage apenas ao evento atual, mas também ao histórico condensado no estado atual.

### Ativo, limitado e cooling down
Quando uma requisição chega, o sistema sai do estado inicial e entra em ativo, o que indica operação dentro do limite esperado. Ao atingir um limite definido, ele transita para limitado, sinalizando que a política de controle passou a restringir o comportamento. Depois, entra em cooling down, estado temporário em que a janela é reiniciada antes de permitir retorno ao estado ativo.

### Bloqueio por abuso
O estado bloqueado modela uma regra mais severa do que a limitação temporária. Se durante o cooling down o sistema detectar abuso, a transição deixa de apontar para recuperação e passa a apontar para bloqueio permanente. Esse tipo de modelagem é útil porque separa claramente penalidades temporárias de penalidades definitivas, evitando que a regra fique implícita em texto solto ou espalhada no código.

### Regras de negócio com status e flags
Muitas regras de negócio dependem de status, flags e condições temporárias registradas no sistema. Nesses casos, o state diagram ajuda a visualizar por que determinada ação foi permitida, negada, adiada ou redirecionada para outro processamento. Se um item está em certo estado, isso implica que ele percorreu transições específicas; essa rastreabilidade melhora revisão de regra, alinhamento entre times e manutenção futura.

### Aplicação prática em Mermaid
Em Mermaid, o state diagram permite descrever a máquina de estados como texto versionável, assim como os outros diagramas já trabalhados. O passo prático é listar os estados relevantes, nomear as transições com os eventos de negócio e verificar se cada mudança de comportamento do sistema está ancorada em um estado explícito. Se uma regra depende de “status atual + evento recebido”, esse formato tende a comunicar melhor do que um fluxo puramente procedural.

## Transcrição

**[00:01]** Bom, pessoal, então, no vídeo anterior eu estava dando uma passada rápida aqui com vocês sobre a parte dos diagramas Mermaid. Recomendo, sim, que você se aprofunde. Ele tem diversos tipos, inclusive C4, se você olhar aqui. Novamente, pelo menos até o momento, eu prefiro ver o C4 através do Plane2ML. Eu acho que tem muitos detalhes que a gente consegue trabalhar daquela forma e etc. Por outro lado, Tem que ser plain to ML, a gente meio que tem que compilar e etc e tudo mais, e no caso do Mermaid a gente não precisa disso e de forma geral ele é bem fácil. Recomendo que você teste, que você brinque e chegue aí até a sua própria conclusão, tá? Tem mais um tipo de...

**[00:49]** de diagrama que eu quero mostrar aqui pra vocês, que são os diagramas de estado, tá? Então, quer ver, ó? Diagrama de estado, né? State diagram aqui, ó. Ele mostra os estados possíveis dentro de um sistema e suas transações, ele é indicado pra workflow, entender automação, máquina de estado, ou seja, qualquer coisa que armazena um estado que vai ser utilizado para ser tomada alguma outra decisão, tá? Ou seja, a gente consegue entender como que o sistema reage. Esse exemplo aqui, tá, galera, não é necessariamente a ver com o Rate Limiter, tá? Mas, basicamente, tem o sistema aqui parado, ou seja, não tem estado nenhum, bateu a requisição, ele fica ativo. Se atingiu um determinado limite, o que vai acontecer? Ele está limitado nesse momento, ou seja, cada carinha desse é um estado que ele fica. Aí, depois disso, eu tenho janela reiniciando, ou seja, cooling down. Ou seja, ele fica esperando naquele estado até que eu possa reiniciar a janela e voltar com o sistema ativo aqui para mim.

**[01:49]** Aqui eu tenho um outro caso, que quando ele vai ser ativo, ou seja, significa que as minhas requisições estão dentro do meu limite. Agora, nesse caso aqui, quando ele está culling down, eu posso identificar um determinado abuso, e se esse abuso for detectado, esse cara está bloqueado permanentemente e acabou. Então, é basicamente isso que acontece, ou seja, cada ponto desse é o estado que existe no sistema naquele momento. E isso aí realmente é bem interessante para que a gente consiga entender como que as coisas funcionam em determinadas situações. E eu vou dar um exemplo que talvez possa te ajudar e te provocar para você utilizar esse tipo de diagrama. Sabe quando a gente tem regras de negócio?

**[02:35]** e essas regras de negócio, baseado em um determinado status, faz com que o sistema se comporte de um jeito e que ele grave dados em algum outro lugar por conta daquela forma. Ou seja, sabe quando um determinado status ou determinadas flags ou situações temporárias que aconteçam no sistema, aconteçam, estejam ali no nosso sistema, esse tipo de diagrama é interessante, porque você consegue ver como está o estado das coisas, ou seja, se algo está nesse estado é porque ele passou por esse fluxo aqui. Então, é algo interessante. Verifique se faz sentido, inclusive, para você utilizar no seu dia a dia. Fechou? Próximo vídeo, vamos ali finalmente IDE novamente ver esses caras sendo gerados. Vamos nessa, galera.

---

← [Prática, Class e ER Diagram](../m05-diagramas-design-e-arquitetura/fc07-m05-a11-pratica-class-e-er-diagram.md) · [Gerando diagramas Mermaid com IA](../m05-diagramas-design-e-arquitetura/fc07-m05-a13-gerando-diagramas-mermaid-com-ia.md) →
