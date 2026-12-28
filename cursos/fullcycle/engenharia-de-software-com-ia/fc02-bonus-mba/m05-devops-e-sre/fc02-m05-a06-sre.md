---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Devops e SRE"
aula: 6
titulo: "SRE"
duracao: "14:48"
status: pendente
conteudo_id: 15405
video_id: "40a668fa-2bd6-42dc-913b-e014a680a526"
temas: []
---

# SRE

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Devops e SRE](fc02-m05-devops-e-sre.md)

← [Cargo e evolução](../m05-devops-e-sre/fc02-m05-a05-cargo-e-evolucao.md) · [Iniciando nosso System Design (estudo de caso da Uber)](../m06-encontros-no-zoom-uber/fc02-m06-a01-iniciando-nosso-system-design-estudo-de-caso-da.md) →

## Resumo da plataforma

### Confiabilidade orientada ao negócio
Confiabilidade não é um valor absoluto; ela depende da criticidade do serviço para o negócio. Um sistema interno usado por poucas pessoas pode tolerar indisponibilidade maior sem comprometer a empresa, enquanto um serviço central, como busca ou pagamento, exige tolerância mínima a falhas. Por isso, confiabilidade aceitável só faz sentido quando vinculada ao impacto real da interrupção.

### Custo versus alta disponibilidade
Alta disponibilidade tem custo técnico e financeiro crescente. Replicar servidores em múltiplas zonas de disponibilidade, operar em multirregião e duplicar bancos de dados aumenta a resiliência, mas também aumenta complexidade e investimento. A decisão correta não é maximizar disponibilidade em qualquer cenário, e sim ajustar o nível de proteção ao valor e à criticidade do sistema.

### SLO e SLA
SLA é o acordo externo que define a garantia oferecida ao cliente, como um limite máximo de indisponibilidade por mês. SLO é a meta interna usada pela engenharia para operar com margem de segurança acima desse acordo. Se o SLA permite uma hora fora do ar, o SLO precisa ser mais restritivo, porque a operação não pode trabalhar no limite exato da promessa comercial.

### Error budget
Error budget é a quantidade de falha tolerada dentro de um período, derivada da meta de confiabilidade definida. Se o serviço pode ficar uma hora indisponível no mês e já consumiu 20 minutos, restam 40 minutos de orçamento de erro. Esse orçamento transforma confiabilidade em critério operacional concreto: quando ele é consumido rápido demais, a equipe precisa priorizar correção, contenção de risco e revisão de mudanças.

### Métricas operacionais de resposta
Retomando a base de métricas e observabilidade já conhecida, SRE amplia o uso desses sinais para medir a eficiência da resposta operacional. Importa acompanhar quanto tempo leva para detectar a falha, diagnosticar a causa e restaurar o serviço, porque cada etapa prolongada aumenta o impacto no negócio. Essas métricas deixam de servir apenas para monitorar sintomas e passam a orientar melhoria contínua da operação.

### Falhas de terceiros também são responsabilidade do sistema
Quando um gateway de pagamento, a Cefaz ou outro provedor externo falha, o cliente final não separa a origem do problema da experiência do serviço. Para o negócio, a indisponibilidade continua sendo do sistema entregue ao usuário, mesmo que a causa esteja fora do controle direto da equipe. Isso muda a postura de engenharia: integrações externas precisam ser tratadas como fontes previsíveis de risco operacional.

### SRE orientado à prevenção de recorrência
SRE não se organiza em torno de culpa, e sim em torno de recorrência. Depois de um incidente, a pergunta principal não é quem errou, mas que mudança estrutural impede que o mesmo padrão volte a derrubar o serviço. Essa abordagem desloca o foco de defesa organizacional para aprendizado técnico e redução permanente de fragilidade.

### Mitigação estrutural com redundância
Retomando o cenário do sistema já entregue e operado, a camada nova de confiabilidade aparece quando a equipe projeta alternativas para falhas inevitáveis. Se um gateway de pagamento sai do ar, a mitigação pode ser operar com dois gateways; se uma zona de disponibilidade falha, a mitigação pode ser distribuir o sistema em múltiplas zonas; se a região inteira falha, a resposta pode ser multirregião. Cada mecanismo reduz um tipo de risco específico, mas consome mais custo e mais complexidade operacional.

### Infraestrutura como código como resposta a incidentes
Infraestrutura como código transforma recuperação em procedimento reproduzível, em vez de depender de reconstrução manual sob pressão. Quando a infraestrutura é declarativa, a equipe consegue recriar ambientes, mover cargas e restaurar componentes com mais velocidade e previsibilidade. Ferramentas como Terraform entram nesse contexto como mecanismo de mitigação de incidentes, não apenas como conveniência de automação.

### DevOps como base operacional necessária
DevOps continua sendo a base que sustenta automação, fluxo de entrega e operação compartilhada, mas isso não basta para garantir confiabilidade mensurável. SRE depende dessa base para reduzir tempo de recuperação, acelerar descoberta de falhas e executar mudanças com segurança. A diferença é de foco: DevOps viabiliza a operação integrada; SRE usa essa base para perseguir metas explícitas de confiabilidade e transformar incidentes em melhorias sistêmicas.

### Aplicação prática no mesmo sistema
Retomando o mesmo sistema já operado com práticas DevOps, o próximo passo é definir qual indisponibilidade o negócio tolera, converter isso em SLO e manter um SLA coerente com essa meta. Em seguida, a equipe mede consumo de error budget e acompanha tempos de detecção, diagnóstico e restauração para saber se a operação está reagindo rápido o suficiente. Quando surgem incidentes internos ou externos, a resposta madura não é apenas corrigir o evento atual, mas introduzir redundância, automação declarativa e mudanças arquiteturais que reduzam a chance de repetição.

## Transcrição

_Sem legenda na plataforma. Transcrição pendente._

---

← [Cargo e evolução](../m05-devops-e-sre/fc02-m05-a05-cargo-e-evolucao.md) · [Iniciando nosso System Design (estudo de caso da Uber)](../m06-encontros-no-zoom-uber/fc02-m06-a01-iniciando-nosso-system-design-estudo-de-caso-da.md) →
