---
tipo: material
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Asimov Associates – WebApp para gestão de escritório de advocacia"
aula: 18
titulo: "Quiz – 4"
duracao: ""
status: material
conteudo_id: 66231
video_id: ""
temas: []
---

# Quiz – 4

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Asimov Associates – WebApp para gestão de escritório de advocacia](da29-m10-asimov-associates-webapp-para-gestao-de.md)

← [Erros e o fim do Projeto](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a17-erros-e-o-fim-do-projeto.md) · [Aula Extra CSS](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a19-aula-extra-css.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. I. No projeto Sales Analysis, uma transformação logarítmica é aplicada aos preços para melhorar a visualização. II. O componente dcc.Store é usado para armazenar dados entre callbacks de forma segura por sessão.**

- I – Falsa; II – Verdadeira
- I – Falsa; II – Falsa
- I – Verdadeira; II – Verdadeira
- I – Verdadeira; II – Falsa

**2. Analise este código para IDs dinâmicas: id={'type': 'editar-processo', 'index': df.iloc[idx]['num_processo']} O que este ID permite fazer?**

- Identificar qual processo específico está sendo editado usando Pattern-Matching Callbacks
- Conectar diretamente com o banco de dados
- Criar apenas um botão por página
- Acelerar o carregamento da página

**3. No projeto Sales Analysis, observe este código para tratamento de outliers: Q1 = dff[color].quantile(0.25) Q3 = dff[color].quantile(0.75) IQR = Q3 - Q1 upper_bound = Q3 + 1.5 * IQR Qual é o objetivo deste tratamento?**

- Ordenar os dados do menor para o maior
- Calcular a média dos preços
- Converter preços para escala logarítmica
- Identificar e limitar valores extremos usando o método IQR

**4. Compare as vantagens de usar SQLite versus arquivos CSV para armazenar dados:**

- SQLite: apenas para dados pequenos; CSV: para qualquer tamanho
- SQLite: requer servidor; CSV: funciona localmente
- SQLite: suporte a transações e consultas complexas; CSV: apenas leitura sequencial
- SQLite: mais lento; CSV: melhor para múltiplos usuários

**5. Para criar uma conexão com banco SQLite no Python, você deve usar o comando __________.**

- sqlite3.open(‘database.db’)
- sqlite3.create(‘database.db’)
- sqlite3.new(‘database.db’)
- sqlite3.connect(‘database.db’)

**6. I. O arquivo Procfile é necessário para deploy no Heroku e especifica como iniciar a aplicação. II. Dividir um projeto Dash em múltiplos arquivos (components) dificulta a manutenção do código.**

- I – Verdadeira; II – Verdadeira
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Falsa
- I – Falsa; II – Falsa

**7. Para capturar todos os botões que seguem um padrão de ID dinâmica em um callback, você deve usar __________ no Input.**

- EVERY
- ALL
- MATCH
- PATTERN

**8. Qual é o comando SQL usado para criar uma tabela apenas se ela não existir?**

- CREATE UNIQUE TABLE processos
- CREATE TABLE processos
- CREATE TABLE IF NOT EXISTS processos
- CREATE NEW TABLE processos

**9. No callback de filtros do projeto Asimov Associates, qual é o propósito deste código? ctx = dash.callback_context trigger_id = ctx.triggered[0]['prop_id'].split('.')[0]**

- Identificar qual componente disparou o callback
- Verificar se o callback foi executado corretamente
- Limpar os dados do formulário
- Conectar com o banco de dados

---

← [Erros e o fim do Projeto](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a17-erros-e-o-fim-do-projeto.md) · [Aula Extra CSS](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a19-aula-extra-css.md) →
