---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "System design e requisitos de engenharia"
aula: 2
titulo: "Plano de capacidade"
duracao: "03:29"
status: transcrita
conteudo_id: 15975
video_id: "8a6feb5c-0267-444c-9d9d-8d2d2926c3b7"
temas: []
---

# Plano de capacidade

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [System design e requisitos de engenharia](fc02-m01-system-design-e-requisitos-de-engenharia.md)

← [System design e requisitos de engenharia](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a01-system-design-e-requisitos-de-engenharia.md) · [Entidades Core](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a03-entidades-core.md) →

## Resumo da plataforma

### Plano de capacidade
Plano de capacidade traduz requisitos não funcionais, já definidos anteriormente, em números que restringem a arquitetura. Ele estima volume de usuários, consumo de recursos computacionais, uso de disco, bandwidth e comportamento em picos de acesso. Sem essa camada quantitativa, o desenho do sistema fica genérico demais e não distingue um cenário com 10 usuários simultâneos de outro com 1 milhão. Em System Design, essa diferença muda diretamente a escolha de banco, particionamento, distribuição de carga e custo operacional.

### Usuários ativos e simultaneidade
Usuários ativos representam a parcela da base que realmente usa o sistema em uma janela relevante, e não apenas o total de contas cadastradas. O número de usuários simultâneos é ainda mais crítico, porque ele pressiona processamento, conexões, filas e persistência ao mesmo tempo. Uma aplicação com muitos cadastrados, mas baixa simultaneidade, exige decisões diferentes de outra com alta concorrência concentrada. Retomando o cenário de solicitar corrida, o volume simultâneo de passageiros e motoristas define o tamanho real da carga que a arquitetura precisa suportar.

### Pico de utilização
Pico de utilização é o momento em que a demanda sobe acima do comportamento normal e passa a governar o dimensionamento do sistema. Em mobilidade, o fim de um show ou evento concentra muitas solicitações em poucos minutos, o que torna a média insuficiente para projetar capacidade. Arquitetura é pressionada por picos, não apenas por médias, porque indisponibilidade e degradação costumam aparecer nesses momentos. Por isso, o plano de capacidade precisa perguntar quando os picos acontecem, quanto duram e quão acima da média eles ficam.

### Escrita intensiva versus leitura intensiva
A proporção entre escrita e leitura orienta decisões centrais de persistência e escalabilidade. Sistemas de escrita intensiva sofrem mais com contenção, latência de confirmação, particionamento e volume de operações de gravação; sistemas de leitura intensiva tendem a priorizar cache, replicação e distribuição eficiente de consultas. Essa distinção não é cosmética: ela altera o desenho do banco, o uso de réplicas e a estratégia de throughput. No fluxo de solicitar corrida, a criação de solicitações e atualizações de estado pode pressionar escrita de forma relevante em períodos de pico.

### Tráfego médio por usuário e bandwidth
Tráfego médio por usuário é uma estimativa de quantos dados cada usuário consome ou produz em um intervalo de tempo. Mesmo sendo aproximado, esse número permite projetar bandwidth total e, com isso, estimar custo de rede e impacto operacional. Quanto maior o payload médio e a quantidade de usuários ativos, maior a pressão sobre links, gateways e serviços distribuídos. Em capacidade, aproximações razoáveis são melhores do que ausência de números, porque já permitem comparar alternativas arquiteturais.

### Armazenamento e horizonte de crescimento
Armazenamento precisa ser estimado no tempo, não apenas no instante atual. Medir quantos terabytes serão necessários em um dia, um ano ou cinco anos expõe se o problema é apenas de volume atual ou de crescimento acumulado. Esse horizonte influencia retenção de dados, modelagem do banco, estratégia de particionamento e custo de longo prazo. Retomando o mesmo exemplo, o histórico de corridas, eventos e estados operacionais pode crescer de forma contínua e alterar a arquitetura mesmo que a carga inicial pareça pequena.

### Custo operacional como consequência do volume
Capacidade não serve apenas para saber se o sistema funciona; ela também revela quanto custa operá-lo. Usuários ativos, picos, bandwidth e armazenamento se convertem em consumo de infraestrutura e, portanto, em orçamento. Uma arquitetura tecnicamente viável pode ser economicamente inadequada se o volume projetado não for compatível com o custo recorrente. Por isso, planejar capacidade é parte da decisão arquitetural, e não uma atividade separada de finanças.

### Levantamento ativo de informações
Dados de capacidade raramente chegam completos, então o arquiteto precisa perguntar explicitamente o que está faltando. Se ninguém informa quantidade de usuários ativos, picos, perfil de leitura e escrita ou crescimento esperado, essas lacunas impedem decisões justificáveis. O hábito correto é transformar incerteza em perguntas objetivas e usar as respostas para restringir o design. Arquitetura madura não assume números silenciosamente; ela os busca antes de decidir.

## Transcrição

**[00:00]** bom pessoal, no vídeo anterior a gente falou sobre System Design e agora sobre System Design e principalmente sobre requisitos de engenharia, agora a gente vai dar o próximo passo aqui e nós vamos falar sobre outro ponto que você tem que saber na hora que você vai criar um System Design que no final das contas é plano de capacidade, o que que é um plano de capacidade no final das contas galera, o plano de capacidade é baseado nesses requisitos que eu tenho, eu preciso ter uma ideia de volume de recursos computacionais, de disco, banda, picos de acesso que o sistema vai ter. Afinal de contas, uma coisa é eu falar que o meu sistema tem 10 usuários simultâneos, outra coisa é falar que o meu sistema tem 1 milhão de usuários simultâneos.

**[00:49]** Ou seja, isso muda completamente a forma como eu vou desenhar a aplicação. Então, normalmente, quando a gente está falando em plano de capacidade, a gente está falando em relação à quantidade de usuários, usuários ativos. A gente fala também em pico de utilização, porque às vezes, sei lá, no caso do Uber, a gente pode estar querendo... Acabou de terminar um show, ou seja, vai ter um pico de utilização ali muito grande, né? Então, pico de utilização. Aí, normalmente, a gente vai ver se essa é uma aplicação de escrita intensiva versus a leitura intensiva certo?

**[01:36]** outra coisa que a gente vai ter quantidade de usuários usuários ativos, aqui é a quantidade vou colocar aqui, quantidade de usuários ativos? Usuários ativos, aqui é a quantidade, né? Vou colocar aqui, quantidade de usuários ativos. Aí, a gente pode colocar é quanto de tráfego é gerado em média por usuário. Isso aí pode ser uma aproximação, mas isso aí pode ajudar a gente a descobrir o nosso custo com tráfego, com banda. Agora a gente tem que pensar em armazenamento. Quanto, por exemplo, que eu vou gastar, quanto de armazenamento? Ou seja, eu posso colocar aqui quantos terabytes que eu vou utilizar em um ano, um dia, cinco anos e etc.

**[02:30]** Ou seja, eu preciso ter uma ideia de como que eu vou trabalhar com armazenamento aí das minhas informações. Porque no final do dia, eu vou querer saber quantos usuários, eu vou ter picos de usuário, eu vou ter muito mais escrita, quanto de tráfego, de bandwidth que eu vou utilizar, isso muda muito completamente a forma como eu vou planejar custos da minha aplicação. O armazenamento também, porque depende inclusive a forma de como eu vou modelar o meu banco de dados e coisas desse tipo, tá? Então, isso aí pra gente é super importante mesmo, tá? Então, plano de capacidade. E uma outra sacada é sempre você ter o dom de perguntar isso. Se alguém não te passa o que você vai fazer, você vai perguntar. Bacana? Então, esse é um ponto importante.

**[03:18]** Falamos de plano de capacidade. Depois a gente vai passar agora por entidades, tá? Que são relacionadas aos nossos requisitos ali funcionais. Fechou? Vamos nessa.

---

← [System design e requisitos de engenharia](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a01-system-design-e-requisitos-de-engenharia.md) · [Entidades Core](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a03-entidades-core.md) →
