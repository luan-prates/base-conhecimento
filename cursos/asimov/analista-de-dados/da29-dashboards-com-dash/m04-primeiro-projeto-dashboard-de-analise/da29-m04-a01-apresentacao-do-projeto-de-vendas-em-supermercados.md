---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Primeiro projeto – Dashboard de análise de vendas em supermercados"
aula: 1
titulo: "Apresentação do projeto de vendas em supermercados"
duracao: "02:37"
status: transcrita
conteudo_id: 1842
video_id: "910e022d-aea6-4d61-a876-8d15a2492523"
temas: []
---

# Apresentação do projeto de vendas em supermercados

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Primeiro projeto – Dashboard de análise de vendas em supermercados](da29-m04-primeiro-projeto-dashboard-de-analise.md)

← [Detecção de triggers em callbacks](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a05-deteccao-de-triggers-em-callbacks.md) · [Ingestão de dados](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a02-ingestao-de-dados.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** E agora que vocês já viram os módulos principais de Plotly e de Dash, eu espero que tenham entendido um pouco do conceito, do layout, dos callbacks. Eu quero desenvolver um projetinho que une tudo o que a gente já estudou até agora, ele é bem simples, mas esse projeto vai servir para meio que condensar tudo o que a gente já viu até então. Então, eu tenho aqui um conjunto de dados que vai servir de base para esse nosso projeto. Ele contém transações ocorridas em supermercados de uma certa empresa. Então, aqui a gente tem três filiais deles, de três cidades diferentes, que levam o nome de A, B e C. É um conjunto de dados fictício, mas ele se assemelha muito ao que se assemelharia a um conjunto de dados real. A gente tem nessas três filiais as cidades correspondentes. Eu tenho aqui um tipo de membro, ou seja, que tipo de relação os clientes têm nessa empresa com o supermercado em si, são membros ou pessoas normais, o gênero dessas pessoas, a gente tem o tipo do produto que ela está comprando, a clássica aqui, o preço, a quantidade, algumas informações de taxa, a data na qual aconteceu, a hora do dia que aconteceu, o tipo de pagamento, aqui algumas informações de taxas, também outras taxas, e aqui a gente tem o faturamento e uma avaliação que a pessoa deu.

**[01:17]** Então, se vocês pararem para pensar, tem muita informação aqui. A gente poderia dispor e reapresentar e mostrar esses dados de muitas formas diferentes, mas para simplificar, eu pensei num projetinho assim. Ele é bem simples, não é tão bonito também, até porque a gente vai ver um módulo depois de estilização, como fazer para deixar nossos dashboards bonitos, mas aqui é importante que vocês entendam o conceito funcional dele. Então, eu coloquei aqui três checkboxes, que vai permitir que esses meus gráficos aqui se filtrem em função do que eu marcar. Então, eu posso deixar qual cidade eu quero ver os dados, se eu deixar os três, eu vejo de todas. Aqui embaixo, eu tenho o faturamento, no caso, para cada tipo de transação financeira, e aqui, por grupo de produto, como é que está distribuído essas operações, como é que está distribuído o investimento, a receita total da empresa.

**[02:09]** Eu poderia desmarcar aqui, ele me mostraria só uma a uma. Então, eu poderia mostrar só essa Mandalay aqui. E eu também poderia trocar todos esses valores aqui pelo rating, ou seja, qual a nota média que cada um desses clientes está dando nas cidades específicas, ou em função do gênero, ou alguma outra coisa. Aqui, a gente também teria o rating em função dos próprios tipos de produtos e do tipo de pagamento. Então, vamos começar a replicar esse projeto agora.

---

← [Detecção de triggers em callbacks](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a05-deteccao-de-triggers-em-callbacks.md) · [Ingestão de dados](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a02-ingestao-de-dados.md) →
