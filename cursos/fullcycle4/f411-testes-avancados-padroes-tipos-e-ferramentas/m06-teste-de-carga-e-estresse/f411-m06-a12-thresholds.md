---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testes avançados: Padrões, tipos e ferramentas"
modulo: "Teste de carga e estresse"
aula: 12
titulo: "Thresholds"
duracao: "03:40"
status: transcrita
conteudo_id: 16063
video_id: "64207ae7-63b0-41b7-b5b6-0f207cbfb383"
temas: []
---

# Thresholds

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testes avançados: Padrões, tipos e ferramentas](../f411-testes-avancados-padroes-tipos-e-ferramentas.md) › [Teste de carga e estresse](f411-m06-teste-de-carga-e-estresse.md)

← [Visualização de métricas](../m06-teste-de-carga-e-estresse/f411-m06-a11-visualizacao-de-metricas.md) · [Criando um teste de Estresse](../m06-teste-de-carga-e-estresse/f411-m06-a13-criando-um-teste-de-estresse.md) →

## Transcrição

**[00:00]** Algo muito importante, principalmente quando nós adicionamos testes de carga na nossa pipeline de CACD, é nós termos os critérios de aceitação muito bem definidos. E esses critérios de aceitação podem ser explicitados aqui no nosso arquivo de testes através dos thresholds que fazem parte do nosso options. Então nós definimos aqui thresholds e depois cada uma das nossas chaves, as chaves desse objeto aqui, representam uma métrica específica. Nós temos aqui, por exemplo, a métrica que indica quantas requisições falharam. E aqui do lado direito nós colocamos então quais são as condições aceitáveis para aquela métrica. Aqui nós estamos dizendo que a taxa de erro deve ser menor do que 1%. Então, rate, que seria a função de agregação, deve ser menor do que 0.01. Enquanto isso, nós também estamos definindo aqui que a duração das nossas chamadas HTTP, em média, deve ser menor do que 20 milissegundos. Porém, nós também queremos aplicar algumas outras verificações em cima dessa métrica.

**[01:06]** Nós queremos que a mediana seja menor do que 12, o valor mínimo seja menor do que 5, o P90 seja menor do que 25, o P95 menor do que 30 e o P99.9 deve ser menor do que 40. Então, observe que esse P aqui, na verdade, é uma função um pouco mais genérica. Nós poderíamos colocar qualquer valor aqui dentro, poderíamos colocar 80, 70 e assim por diante. Então nós podemos definir aqui os critérios de aceitação baseados nessas funções de agregação para cada uma das métricas disponíveis. Além disso, nós também conseguimos verificar os nossos cheques. Então, nós estamos dizendo aqui que a taxa de cheques aceitos que passaram deve ser maior do que 90%. E bom, quando qualquer um desses critérios aqui não forem atendidos durante uma execução, nós teremos o status de erro na saída dos nossos testes.

**[02:01]** Nós teremos essa informação também visualizada ali no nosso relatório, por que os nossos thresholds não passaram e além disso nós teremos esse status de erro na execução do comando K6 run e isso é legal porque nos permite que lá na nossa pipeline a gente defina um stage para rodar esses testes de carga e caso exista algum problema caso o que nós estamos subindo não atenda a esses critérios de aceitação, a nossa pipeline então será interrompida com o status de falha. Bom, vamos executar aqui para nós darmos uma olhada em como isso funciona, não tem nenhum segredo, eu vou simplesmente rodar k6 run load test e quando finalizar nós vamos dar uma olhada aqui no output da nossa execução. e quando finalizar nós vamos dar uma olhada aqui no output da nossa execução. Execução finalizada e observe aqui que nós temos um status de erro.

**[02:52]** O comando finalizou com erro porque nós temos aqui thresholds nas métricas de HTTP request duration que foram ultrapassados. Observe aqui um pouco mais acima que nós temos de forma explícita quais são esses critérios que não foram atingidos. A nossa mediana não foi menor do que 12, como nós estávamos esperando, foi 12,77. O P95 não foi menor do que 30, foi na verdade 34,06. E o nosso P99.9 foi bem acima de 40%, ou de 40 milissegundos, melhor dizendo. Foi na verdade 230.75. Então, esses thresholds aqui são muito importantes para garantir que a gente não vai subir nada, que a gente não terá um status de sucesso, quando na verdade nós não atendemos aos critérios de aceitação da nossa aplicação.

---

← [Visualização de métricas](../m06-teste-de-carga-e-estresse/f411-m06-a11-visualizacao-de-metricas.md) · [Criando um teste de Estresse](../m06-teste-de-carga-e-estresse/f411-m06-a13-criando-um-teste-de-estresse.md) →
