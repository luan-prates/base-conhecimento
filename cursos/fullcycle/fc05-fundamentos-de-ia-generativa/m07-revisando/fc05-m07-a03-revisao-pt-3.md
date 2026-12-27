---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Fundamentos de IA Generativa"
modulo: "Revisando"
aula: 3
titulo: "Revisão pt.3"
duracao: "04:49"
status: transcrita
conteudo_id: 16407
video_id: "9008f4c7-7b2b-44a7-b0de-014f837b7946"
temas: []
---

# Revisão pt.3

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Fundamentos de IA Generativa](../fc05-fundamentos-de-ia-generativa.md) › [Revisando](fc05-m07-revisando.md)

← [Revisão pt.2](../m07-revisando/fc05-m07-a02-revisao-pt-2.md) · [Revisão pt.4](../m07-revisando/fc05-m07-a04-revisao-pt-4.md) →

## Resumo da plataforma

### Eficiência na adaptação de LLMs
Escalar e personalizar LLMs custa caro porque o volume de parâmetros, memória e processamento cresce muito rápido. Em ambientes com grande infraestrutura, pré-treinamento e fine-tuning completo podem ser viáveis; fora desse contexto, a restrição principal passa a ser custo operacional. A questão prática deixa de ser apenas “como melhorar o modelo” e passa a ser “como adaptar sem refazer tudo”. É nesse ponto que técnicas de eficiência se tornam centrais para uso real.

### LoRA e adaptação de baixo rank
LoRA, de Low-Rank Adaptation, especializa um modelo sem alterar diretamente seus pesos originais. Em vez de retreinar todos os bilhões de parâmetros, ele injeta componentes adicionais de baixo rank entre camadas já existentes e treina apenas esses complementos. O efeito prático é um fine-tuning muito mais barato e rápido, preservando a base do modelo e reduzindo a necessidade de infraestrutura pesada. Isso atende bem pesquisadores e empresas que precisam personalizar um Transformer ou LLM com budget limitado.

### O que o LoRA resolve na prática
Retomando o cenário de adaptação do modelo ao caso de uso, LoRA funciona como um “plugin” treinável acoplado à rede já pronta. A base continua congelada, enquanto os ajustes ficam concentrados em pequenas matrizes adicionais que direcionam o comportamento do modelo para o domínio desejado. Essa estratégia reduz memória, tempo de treinamento e custo de atualização, sem exigir reconstrução completa do modelo. Na maioria dos casos, esse nível de adaptação já é suficiente para resolver o problema de especialização.

### Quantização em 8 bits e 4 bits
Quantização reduz a precisão numérica usada para representar pesos e ativações do modelo, por exemplo de 32 bits para 8 bits ou 4 bits. A motivação é direta: números menores ocupam menos memória e exigem menos largura de banda e processamento durante a execução. O ganho operacional costuma ser grande o bastante para viabilizar inferência em hardware mais modesto, com perda de qualidade relativamente pequena. Por isso, quantização é uma técnica de eficiência computacional antes de ser apenas uma otimização matemática.

### Execução local e em dispositivos embarcados
Quando a quantização é bem aplicada, modelos robustos podem sair de ambientes exclusivamente de datacenter e passar a rodar em laptop ou dispositivo embarcado. Isso muda o desenho de produto, porque reduz dependência de infraestrutura remota e abre espaço para uso com menor custo e maior portabilidade. A troca envolvida é aceitar uma pequena degradação de performance em troca de uma redução drástica de memória e processamento. Em muitos cenários, essa troca é vantajosa porque preserva a essência da capacidade do modelo com custo muito menor.

### Arquitetura de especialistas com ativação seletiva
MoE, ou Mixture of Experts, altera a arquitetura para que nem todas as partes do modelo sejam ativadas a cada input. Em vez disso, um mecanismo de roteamento seleciona apenas os especialistas mais relevantes para processar aquela entrada. O modelo deixa de gastar recurso computacional com blocos que não agregam valor para a tarefa corrente. Isso melhora eficiência sem exigir que toda a capacidade da rede esteja ativa o tempo todo.

### Roteamento seletivo e economia computacional
Retomando a ideia de personalizar e escalar sem custo proibitivo, MoE introduz uma camada intermediária de decisão, comparável a um middleware de roteamento. Para cada input, esse mecanismo decide quais especialidades devem ser acionadas e a resposta é produzida com base apenas nelas. O resultado é economia de tempo, energia e capacidade computacional, especialmente quando o modelo precisa atender muitos tipos de demanda. Essa arquitetura é útil quando a prioridade é combinar alta capacidade total com execução mais eficiente por requisição.

### Quando usar cada técnica
LoRA é indicado quando o problema principal é adaptar um modelo existente a um domínio ou tarefa sem refazer o treinamento completo. Quantização é a escolha natural quando o gargalo está em memória, custo de inferência ou necessidade de executar em hardware limitado. MoE faz mais sentido quando a arquitetura precisa escalar capacidade total sem ativar tudo a cada entrada. As três técnicas atacam o mesmo problema geral — viabilidade prática de LLMs — por ângulos diferentes: adaptação, compressão e ativação seletiva.

## Transcrição

**[00:01]** Bom pessoal, bastante conteúdo, mas já tá chegando ao final do nosso curso aqui. Vamos lá. Então, depois a gente fala um pouquinho sobre eficiência e otimização dos modelos de pré-treinamento. Lembra disso? Então, a gente tocou nesse próximo módulo que a gente conversou ali. sobre um dos temas mais críticos da LLM. Como eu escalo e personalizo grandes modelos sem perder eficiência? Porque é caro, gente. É caro, dá trabalho, é complicado. Então, como que eu faço isso de uma forma um pouco mais democrática, financeiramente e estrategicamente falando? Porque dentro das grandes nuvens corporativas, talvez seja possível você treinar um modelo com pré-treinamento e fine-tuning ali mais organizado.

**[00:50]** Mas quando você não tem isso, quando você precisa ser um pouco mais barato, como é que você vai fazer? Então, se você não está nas grandes nuvens corporativas, precisa ter algum tipo de estratégia para isso e a gente falou um pouco disso. Então, a gente falou do LoRa, lembra? Low Ranking Adaption. Então, quando a gente está falando do LoRa, o que ele faz? É como se você instalasse um plugin inteligente no modelo, é como se tivesse algum... assistente aperfeiçoando o que ele está fazendo, alguém organizando as ideias, então ele adiciona ali algumas pequenas diretrizes que a gente chama de baixo rank entre as camadas do modelo original, então ele não vai modificar as camadas originais, ele não vai refazer as conexões neurais, ele vai basicamente adicionar algumas diretrizes ao longo das camadas, original. E com isso, você vai conseguir treinar apenas os complementos, você não precisa treinar o todo. Você coloca os pontos adicionais que você quer de atenção para esse Transformer, para esse LLM.

**[01:55]** sem você ter que trocar todos os bilhões de parâmetros que você conseguiu treinar originalmente naquele modelo. Então, o que você tem de resultado aqui? Um fine-tuning mais barato, mais rápido, mais eficaz de fazer, que é ideal para pesquisador. O cara que está lá na universidade não vai pegar e refazer todo o modelo de treinamento. Às vezes ele tem budget reduzido. e para empresas que precisam fazer isso sem gastar tanto dinheiro. Então a maior parte das vezes isso é o suficiente para resolver o seu problema. A gente falou também de um outro estilo de fazer as coisas. Lembra da quantização? 28 e 24? A gente falou um pouquinho disso, um pouquinho mais chato também. Mas conversamos sobre este assunto também. A gente discutiu então como que a gente reduz a precisão dos números.

**[02:46]** para que o modelo consiga trabalhar de 32 bits para alguma coisa entre 8 e 4 bits e com isso a gente diminui drasticamente o uso de memória e de processamento então a gente tem uma diminuição gigantesca de uso de memória de processamento que vai dar uma diminuição gigantesca em custo mas a gente mostrou que a gente tem impacto mínimo na performance a sua performance não vai ficar uma porcaria ela vai ter um impacto mínimo dado a grande mudança que você vai fazer e com isso você vai poder rodar modelos robustos em um laptop mesmo ou até em um dispositivo embarcado caso você precise sem perder a essência da capacidade de uma de um transformer de uma LLE então aqui é super importante também esse tipo de estratégia traz pra gente essa possibilidade de trabalhar modelos menores sem perder tanta qualidade A gente falou também do Moo, então quando a gente fala do Moo, a gente viu um pouquinho ali como que a gente muda a arquitetura para ao invés da gente ativar todas as partes do modelo o tempo todo, você ligar apenas as especialidades certas que você precisa. Para cada input que você tem, é como se esse modelo consultasse um especialista para ver o que é mais relevante de ser utilizado. Então ele não sai usando tudo, ele tem um meio do caminho ali, um midware, se a gente puder chamar assim, onde ele questiona quais são as partes que ele precisa ligar, usa essas partes e usa elas.

**[04:26]** Então, quando ele usa elas para trazer uma resposta, ele economiza tempo, economiza energia, ele economiza recurso computacional no final do dia, porque ele está sendo eficiente. Então, o MOA traz para a gente esse tipo de estratégia e com isso a gente consegue também gerar um resultado mais positivo no dia a dia.

---

← [Revisão pt.2](../m07-revisando/fc05-m07-a02-revisao-pt-2.md) · [Revisão pt.4](../m07-revisando/fc05-m07-a04-revisao-pt-4.md) →
