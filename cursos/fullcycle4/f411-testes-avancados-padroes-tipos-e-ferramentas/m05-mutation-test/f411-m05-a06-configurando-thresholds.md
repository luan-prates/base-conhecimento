---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testes avançados: Padrões, tipos e ferramentas"
modulo: "Mutation Test"
aula: 6
titulo: "Configurando thresholds"
duracao: "05:48"
status: transcrita
conteudo_id: 16051
video_id: "53b7ecd3-f68c-476e-ac70-98ccc9d2ed06"
temas: []
---

# Configurando thresholds

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testes avançados: Padrões, tipos e ferramentas](../f411-testes-avancados-padroes-tipos-e-ferramentas.md) › [Mutation Test](f411-m05-mutation-test.md)

← [Eliminando os Mutantes](../m05-mutation-test/f411-m05-a05-eliminando-os-mutantes.md) · [Introdução aos testes de carga](../m06-teste-de-carga-e-estresse/f411-m06-a01-introducao-aos-testes-de-carga.md) →

## Transcrição

**[00:00]** Vocês notaram que aqui no relatório gerado pelo Striker, nós temos um destaque para o Mutation Score. Alguns dos valores estão destacados em amarelo, outros em verde e outros em vermelho. Na aula anterior, antes de nós melhorarmos o score da nossa aplicação, nós tínhamos algumas classes que elas estavam destacadas em vermelho. E o motivo é bem claro, né? Aquilo que está em vermelho significa que nós temos um score muito baixo, que precisa ser melhorado, ou seja, muitos montantes sobreviveram. Aquilo que está em amarelo significa que o nosso score é aceitável, porém pode melhorar, enquanto aquilo que está em verde indica um score muito bom. Por padrão, os valores são os seguintes. Até 60% nós temos um score ruim. De 60% até 80% nós temos um score aceitável.

**[00:48]** E de 80% até 100%, nós temos um score bom. Porém, esses valores, eles podem ser alterados através das configurações. Então, observe que nós temos aqui um objeto de thresholds nas nossas configurações, onde o valor default é aquilo que eu já mencionei, 80% e 60%. O high é o limite superior e o low é o limite inferior. Essa opção não está disponível por linha de comando, porém pode ser definida aqui individualmente. Nós temos o break edge, o threshold high e o threshold low. Esse break edge aqui nós falaremos sobre ele daqui a pouco. Nós podemos também configurar no nosso config file. Então nós podemos colocar aquiar no nosso config file então nós podemos colocar aqui esse objeto com esses valores tá inclusive eu já fiz isso aqui já coloquei aqui os valores default e nós podemos brincar um pouquinho com esses valores eu vou colocar aqui por exemplo high como sendo 95 o low como sendo 85 vou deixar o break por enquanto como sendo zero e vou executar aqui o nosso .NET Striker para nós verificarmos a mudança no feedback visual.

**[01:49]** Por enquanto, essas alterações não alteram em nada a execução do nosso comando. Simplesmente vai trazer ali um feedback visual para o nosso relatório. E aqui está o nosso relatório. Observe que nós temos aqui o Mutation Score de 79.07, que é abaixo de 85%, ou seja, o limite inferior, portanto está destacado em vermelho, enquanto nós temos outro de 91.89, que é acima do limite inferior, porém abaixo do limite superior, então esse score aqui é aceitável e ele está destacado em amarelo. Quando é aquilo que é acima de 95%, como nós podemos observar aqui em algumas classes, nós temos aqui 100%, está destacado em verde, certo? Agora só para nós revisarmos, eu acredito que eu falei sobre isso na aula anterior, mas essa coluna da esquerda aqui representa o score comparado ao total de mutantes gerados, mesmo aqueles mutantes que foram ignorados porque aquele trecho de código ali não tinha cobertura de testes.

**[02:49]** Enquanto esse mutation score do coberto por testes indica o contrário. Aqueles mutantes ignorados porque não houve cobertura de testes são ignorados também aqui no cálculo do mutation score, certo? Agora, vamos falar aqui sobre o break edge. Temos esse break edge aqui, que pode ser definido por linha de comando, ou então pode ser definido também dentro do objeto thresholds lá no nosso arquivo de configuração, tá? Que indica o ponto onde o nosso comando vai lançar um erro. Por default é zero, ou seja, nunca haverá um erro. Então, independente do score que nós tivermos, se nós tivermos 0% de score, o nosso .NET Striker, o comando .NET Striker, vai retornar um status de sucesso. Porém, quando nós colocamos algum valor aqui, especificamos um valor para esse parâmetro, se o nosso score for abaixo do valor especificado o .NET Striker vai retornar um status de erro.

**[03:47]** Isso é bem importante porque nós às vezes definimos alguns quality gates que nós chamamos na nossa pipeline de CICD. Então para nós garantirmos que nós não vamos subir nada para a produção que tenha um score menor do que 40% aqui por exemplo nós definimos esse parâmetro como sendo 40, e quando nós tivermos um score abaixo desse valor, a nossa pipeline vai falhar, porque não passou naquele quality gate, não passou naquele critério de aceitação. Nós podemos exemplificar isso aqui na nossa aplicação, colocando, por exemplo, um break de 80%. É claro que esse break aqui precisa ser menor do que low, e o low precisa ser menor do que high, tá? Então nós vamos salvar aqui, nós vamos executar novamente, e teoricamente nós deveríamos ter uma falha, né? Porque o nosso mutation score aqui total é de 79.07.

**[04:40]** Então nós vamos aguardar aqui a execução dos nossos testes mutantes, pra verificar se nós temos esse status de erro. Execução finalizada e aqui nós temos a mensagem de erro, tá? Nosso comando saiu com status de erro, indicando que o nosso score está abaixo do configurado, né? Abaixo do threshold que nós definimos aqui como sendo o breaking point. Parece que nós temos algum trabalho para fazer, né? o breaking point. Parece que nós temos algum trabalho para fazer, ou seja, nós precisamos agora melhorar o nosso score para que a gente consiga subir a nossa aplicação, a nossa release para o ambiente de produção. E assim nós finalizamos essa sessão sobre testes mutantes. É claro que existem algumas outras configurações, porém elas são mais específicas dessa ferramenta do Striker. Eu resolvi mostrar essa parte aqui de Thresholds porque eu acho que a maioria das ferramentas implementam isso e é algo que precisa na verdade ser implementado para que a gente consiga configurar ali o nosso Quality Gate na Pipeline caso a gente deseje utilizar isso como um parâmetro de qualidade para as nossas aplicações.

**[05:42]** Certo? Eu espero que você tenha aprendido bastante com essa sessão. Nós nos

---

← [Eliminando os Mutantes](../m05-mutation-test/f411-m05-a05-eliminando-os-mutantes.md) · [Introdução aos testes de carga](../m06-teste-de-carga-e-estresse/f411-m06-a01-introducao-aos-testes-de-carga.md) →
