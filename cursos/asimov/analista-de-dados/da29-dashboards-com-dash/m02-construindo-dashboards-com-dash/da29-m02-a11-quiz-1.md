---
tipo: material
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Construindo dashboards com Dash"
aula: 11
titulo: "Quiz – 1"
duracao: ""
status: material
conteudo_id: 66220
video_id: ""
temas: []
---

# Quiz – 1

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Construindo dashboards com Dash](da29-m02-construindo-dashboards-com-dash.md)

← [Callbacks com múltiplos inputs](../m02-construindo-dashboards-com-dash/da29-m02-a10-callbacks-com-multiplos-inputs.md) · [O uso de States](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a01-o-uso-de-states.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual é a principal diferença entre Dash e ferramentas como Excel, Power BI e Tableau?**

- O Dash oferece mais flexibilidade na ingestão de dados e permite criar aplicações web completas
- O Dash não permite criar gráficos interativos
- O Dash é mais rápido para criar dashboards simples
- O Dash só funciona com dados em formato CSV

**2. Observe o código abaixo e identifique o problema: @app.callback( Output('output-div', 'children'), Input('input-field', 'value') ) def update_text(input_value): return f'Você digitou: {input_value}'**

- Falta definir o ID do componente
- A sintaxe do decorator está incorreta
- O código está perfeito, sem problemas
- Falta importar o Output e Input do Dash

**3. Qual é o comando correto para instalar o Dash em seu ambiente Python?**

- pip install plotly-dash
- pip install dash
- pip install dash-plotly
- pip install python-dash

**4. Todo projeto em Dash possui dois componentes principais: o __________, onde definimos todos os componentes visuais, e os __________, que são funções que dão vida ao projeto.**

- template, functions
- design, triggers
- structure, methods
- layout, callbacks

**5. Qual é a vantagem principal de usar o parâmetro debug=True ao executar app.run_server()?**

- Os gráficos ficam com melhor qualidade
- O servidor roda mais rápido
- A aplicação atualiza automaticamente quando há mudanças no código
- Permite acesso remoto ao dashboard

**6. Para criar um dropdown no Dash, qual componente deve ser utilizado?**

- core.Dropdown
- dash.Dropdown
- html.Select
- dcc.Dropdown

**7. Analise as seguintes afirmações sobre decorators em Python: I. Decorators são uma forma de modificar o comportamento de funções. II. No Dash, os decorators são usados apenas para estilização visual. III. O símbolo @ seguido do nome da função decorator é a sintaxe padrão do Python.**

- I – Verdadeira; II – Verdadeira; III – Verdadeira
- I – Falsa; II – Verdadeira; III – Falsa
- I – Verdadeira; II – Verdadeira; III – Falsa
- I – Verdadeira; II – Falsa; III – Verdadeira

**8. Sobre a estrutura básica de um projeto Dash: I. É obrigatório separar o layout e os callbacks em arquivos diferentes. II. O comando app.run_server(debug=True) deve aparecer no final do código. III. A instanciação do Dash deve ser feita com app = dash.Dash(__name__).**

- I – Falsa; II – Falsa; III – Falsa
- I – Falsa; II – Verdadeira; III – Verdadeira
- I – Verdadeira; II – Verdadeira; III – Verdadeira
- I – Verdadeira; II – Falsa; III – Verdadeira

---

← [Callbacks com múltiplos inputs](../m02-construindo-dashboards-com-dash/da29-m02-a10-callbacks-com-multiplos-inputs.md) · [O uso de States](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a01-o-uso-de-states.md) →
