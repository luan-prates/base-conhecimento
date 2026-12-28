---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Boas práticas e componentes especiais"
aula: 3
titulo: "Atualizando projetos em tempo real"
duracao: "01:37"
status: transcrita
conteudo_id: 1756
video_id: "0c7df8d7-34f8-4f2b-b563-f9948b2af916"
temas: []
---

# Atualizando projetos em tempo real

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Boas práticas e componentes especiais](da29-m07-boas-praticas-e-componentes-especiais.md)

← [Lidando com variáveis globais – Boas práticas](../m07-boas-praticas-e-componentes-especiais/da29-m07-a02-lidando-com-variaveis-globais-boas-praticas.md) · [Criando tabelas com Dash DataTable](../m07-boas-praticas-e-componentes-especiais/da29-m07-a04-criando-tabelas-com-dash-datatable.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Essa aqui é um pouquinho mais simples. Imagino que vocês querem desenvolver algum aplicativo que de tempo em tempo fique consultando alguma atualização em um banco de dados, ou de tempo em tempo fique consultando alguma coisa no sistema, ou alguma planilha. E vocês precisam que o processo fique garantindo que a visão de tela está atualizada o mais rápido possível. Para esse tipo de projeto, a gente tem aqui um componente criado chamado DCC Interval. Então, de tempos em tempos, ele vai ficar disparando um trigger. E a gente pode configurar esse intervalo de tempo. Então, aqui ele tem um exemplo de um projeto, que eu nem sei se eu consigo ver aqui o resultado dele. É um projeto relativamente complexo, aqui eu não vou entrar em detalhes, mas o mais importante é esse componente DCC Interval sendo implementado aqui.

**[00:45]** Então, ele vai ter um ID. A gente vai passar de quanto tempo esse componente vai disparar o seu evento. E a gente pode ligar isso aqui com qualquer coisa. Então, eu poderia pegar aqui o interval component, se eu pegar o nIntervals, que ele vai ficar mandando a quantidade de vezes que ele já trigou. E é isso aqui ligado com isso, ele vai rodar essa função aqui todas essas vezes e atualizar, por exemplo, aqui o children desse live update text. Então, essa função seria executada todas as vezes que essa função trigasse. Nesse caso, é uma vez por segundo. Então, essa aqui dispara, isso aqui roda, esse daqui atualiza. E se a gente tiver algum tipo de outra atualização que dependa desse, também vai desencadear alguma coisa em cadeia. Então, esse tipo de componente é útil para projetos que usam componentes que atualizam em tempo real.

**[01:32]** É isso. Essa aulinha aqui é bem simples. Vamos para o próximo.

---

← [Lidando com variáveis globais – Boas práticas](../m07-boas-praticas-e-componentes-especiais/da29-m07-a02-lidando-com-variaveis-globais-boas-praticas.md) · [Criando tabelas com Dash DataTable](../m07-boas-praticas-e-componentes-especiais/da29-m07-a04-criando-tabelas-com-dash-datatable.md) →
