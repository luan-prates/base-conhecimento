---
tipo: material
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Layouts profissionais com DBC"
aula: 11
titulo: "Quiz – 2"
duracao: ""
status: material
conteudo_id: 66221
video_id: ""
temas: []
---

# Quiz – 2

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Layouts profissionais com DBC](da29-m05-layouts-profissionais-com-dbc.md)

← [Projeto – Finalizando](../m05-layouts-profissionais-com-dbc/da29-m05-a10-projeto-finalizando.md) · [Introdução ao deploy](../m06-como-colocar-projetos-em-producao/da29-m06-a01-introducao-ao-deploy.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Quando trabalhamos com variáveis globais no Dash, é recomendado usar o componente __________ para isolar dados por sessão de usuário.**

- dcc.Session
- dcc.Memory
- dcc.Global
- dcc.Store

**2. Qual é a forma correta de aplicar um tema do Dash Bootstrap Components?**

- app = dash.Dash(__name__, external_stylesheets=[dbc.themes.DARKLY])
- dbc.apply_theme('DARKLY')
- app = dash.Dash(__name__, theme=dbc.themes.DARKLY)
- app.set_theme(dbc.themes.DARKLY)

**3. No código CSS abaixo, qual será o efeito visual aplicado? .card-padrao:hover { border: 2px solid #333; transition: border 0.6s ease; }**

- O card desaparece com uma transição suave
- O card ganha uma borda mais espessa quando o mouse passa sobre ele
- O card aumenta de tamanho gradualmente
- O card muda de cor quando clicado

**4. Sobre o sistema de grid do Dash Bootstrap Components: I. O sistema divide a tela em 12 colunas. II. É possível definir comportamentos diferentes para diferentes tamanhos de tela. III. Os componentes são Container, Row e Col.**

- I – Falsa; II – Verdadeira; III – Falsa
- I – Verdadeira; II – Falsa; III – Verdadeira
- I – Verdadeira; II – Verdadeira; III – Verdadeira
- I – Falsa; II – Falsa; III – Verdadeira

**5. Qual é a diferença fundamental entre Input e State em um callback do Dash?**

- Não há diferença, são sinônimos
- Input dispara o callback quando muda, State apenas fornece o valor atual
- State é mais rápido que Input
- Input é para texto e State é para números

**6. Para identificar qual componente disparou um callback com múltiplos inputs, devemos usar o objeto __________ e acessar sua propriedade __________.**

- callback, source
- ctx, triggered
- app, context
- dash, trigger

**7. Qual é a vantagem de usar dbc.Card em comparação com um simples html.Div?**

- Os cards só funcionam com gráficos
- Os cards são mais rápidos para renderizar
- Não há diferença prática entre eles
- Os cards oferecem estrutura organizada com header, body e footer, além de estilização consistente

**8. Sobre a responsividade no Dash Bootstrap Components: I. O parâmetro fluid=True faz o container ocupar 100% da largura disponível. II. Breakpoints como ‘sm’, ‘md’, ‘lg’ definem comportamentos para diferentes tamanhos de tela. III. É impossível criar layouts que se adaptem automaticamente a dispositivos móveis.**

- I – Verdadeira; II – Verdadeira; III – Falsa
- I – Falsa; II – Falsa; III – Verdadeira
- I – Verdadeira; II – Falsa; III – Verdadeira
- I – Falsa; II – Verdadeira; III – Falsa

---

← [Projeto – Finalizando](../m05-layouts-profissionais-com-dbc/da29-m05-a10-projeto-finalizando.md) · [Introdução ao deploy](../m06-como-colocar-projetos-em-producao/da29-m06-a01-introducao-ao-deploy.md) →
