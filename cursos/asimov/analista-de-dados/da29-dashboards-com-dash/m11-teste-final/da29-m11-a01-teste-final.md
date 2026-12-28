---
tipo: material
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Teste Final"
aula: 1
titulo: "Teste Final"
duracao: ""
status: material
conteudo_id: 66223
video_id: ""
temas: []
---

# Teste Final

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Teste Final](da29-m11-teste-final.md)

← [Aula Extra CSS](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a19-aula-extra-css.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Analise as afirmações sobre o sistema de grid do Dash Bootstrap Components: I. O sistema é baseado em 12 colunas responsivas. II. É possível definir comportamentos diferentes para telas pequenas (sm), médias (md) e grandes (lg). III. O parâmetro fluid=True em dbc.Container faz o layout ocupar 100% da largura disponível.**

- I – Falsa; II – Falsa; III – Falsa
- I – Falsa; II – Verdadeira; III – Falsa
- I – Verdadeira; II – Verdadeira; III – Verdadeira
- I – Verdadeira; II – Falsa; III – Verdadeira

**2. Qual é a principal vantagem do Dash emrelação a ferramentas tradicionais como Power BI e Tableau?**

- Interface visual mais intuitiva para usuários não técnicos
- Menor consumo de recursos computacionais
- Criação mais rápida de dashboards simples
- Flexibilidade completa na programação e capacidade de criar aplicações web personalizadas

**3. Qual componente é mais adequado para armazenar dados específicos de cada sessão de usuário, evitando conflitos com variáveis globais?**

- Variáveis globais com identificador único
- dcc.Store com storage_type=’session’
- dcc.Interval para atualização periódica
- html.Div oculto com dados em JSON

**4. Sobre preparação para deploy em produção: I. O parâmetro debug=False deve ser usado em produção para desativar ferramentas de depuração. II. O host deve ser configurado como ‘0.0.0.0’ para aceitar conexões externas. III. A porta deve ser configurável via variável de ambiente para compatibilidade com serviços de hosting.**

- I – Falsa; II – Verdadeira; III – Falsa
- I – Falsa; II – Falsa; III – Falsa
- I – Verdadeira; II – Falsa; III – Verdadeira
- I – Verdadeira; II – Verdadeira; III – Verdadeira

**5. Compare as estratégias de deploy entre Heroku e Render para aplicações Dash:**

- Heroku: sem limitações gratuitas; Render: aplicações adormecem após inatividade
- Heroku: aplicações adormecem após 30min de inatividade no plano gratuito; Render: não possui essa limitação
- Heroku: apenas para Python; Render: suporte a múltiplas linguagens
- Heroku: interface mais moderna; Render: apenas linha de comando

**6. Para identificar qual componente específico disparou um callback com múltiplos inputs, você deve usar o objeto __________ e verificar a propriedade __________.**

- dash, activated
- context, source
- ctx, triggered
- callback, trigger

**7. Para expor o servidor Flask subjacente do Dash para uso com servidores de produção como Gunicorn, você deve adicionar a linha __________ no seu código.**

- app.run_server()
- flask_app = app.flask
- server = app.server
- app.create_server()

**8. No contexto de um sistema CRUD com SQLite, analise este código: id={'type': 'deletar-processo', 'index': processo_id} Qual é o propósito desta estrutura de ID?**

- Acelerar consultas no banco SQLite
- Permitir Pattern-Matching Callbacks para identificar qual processo deletar
- Validar se o processo existe antes da operação
- Criar um ID único para cada processo no banco de dados

---

← [Aula Extra CSS](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a19-aula-extra-css.md)
