---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 8
titulo: "Trabalhando com dados"
duracao: "06:37"
status: transcrita
conteudo_id: 7158
video_id: "e48bbafe-81da-44e8-98fb-62afba5e9430"
temas: []
---

# Trabalhando com dados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Arquitetura do Prometheus](../m03-prometheus/f309-m03-a07-arquitetura-do-prometheus.md) · [Tipos de métricas](../m03-prometheus/f309-m03-a09-tipos-de-metricas.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente entendeu um pouco melhor a arquitetura do Prometheus e agora eu quero falar um pouco mais com você sobre os dados, sobre o processo de armazenamento dele e também quais são os tipos de dados e as dimensões desses dados ali pra você. Bacana? Então vamos lá, vamos entender um pouco melhor como esse camarada aqui funciona. Então primeiramente vamos entender um pouco mais sobre o armazenamento e a forma como que isso é realizado. Então o Prometheus ele utiliza um time series database, ou seja, um banco de dados baseado em séries e quando eu falo que ele é em séries é porque ele faz, ele guarda uma informação uma atrás da outra conforme o tempo passa. A gente vai entender um pouco melhor sobre isso daqui a pouco. Um outro ponto importante é que conforme os dados mudam e o tempo passa, ele consegue fazer um armazenamento um pouco mais eficiente. E uma coisa bem interessante em relação a isso é que às vezes, mesmo que o serviço do Prometheus restart, a máquina restart e ele vai começar entre aspas com o dado zero, ele consegue se ligar da onde que ele parou para ele conseguir fazer esses ajustes. Porque olha só que interessante, imagina que é uma hora da tarde e o Prometheus estava pegando esses dados, aí ele saiu do ar e ele voltou a 1h15 e vai ficar um buraco ali no meio.

**[01:37]** E o mais interessante é como que a gente vai, nesse caso, mostrar essas métricas, como que ele vai fazer os cálculos de forma estatística para que esses dados sejam mostrados de uma forma um pouco menos distorcida. Então ele consegue fazer isso, é realmente genial a forma como o pessoal trabalhou. Uma coisa bem interessante e que isso é muito comum, mas é muito comum mesmo, é que ele trabalha com labels para setar propriedades daquela métrica. Então eu tenho uma métrica específica e para essa métrica específica eu consigo adicionar propriedades que acabam virando submétricas dessa métrica principal.

**[02:27]** Então vamos imaginar o seguinte, eu tenho uma métrica que vai ficar mostrando para mim diversos erros, o erro 500, 501, 502, 503, 404 e tudo mais. Então eu tenho essa métrica de erro, mas na hora que acontece o erro eu quero guardar o tipo de erro que isso tem. Então ele vai ter uma label onde ele vai falar qual é o tipo de erro e ele vai guardar essa informação. Então isso aí é algo muito bacana, porque daí na hora que a gente precisar dessa informação, a gente consegue filtrar por aquela label que a gente colocou ao invés de sair criando uma métrica para cada tipo de erro. Uma outra coisa bem interessante aqui é o seguinte, como ele só faz isso, ele tem uma otimização muito específica para esse tipo de caso.

**[03:26]** Então ele garante uma performance muito animal para esses tipos de perguntas, para esses tipos de pontos, do que muitos bancos de dados convencionais que tem que ter muito caso de uso. No caso do Prometheus, ele tem exatamente esse caso de uso que ele vai trabalhar, então ele acaba sendo extremamente otimizado para isso. E quanto mais nova é a informação, mais precisão ele vai mostrar, quanto mais antiga essa informação, ele vai diminuir um pouco a precisão. Ele consegue ter os dados muito bem apurados, mas aí conforme os dados vão ficando mais antigos, ele consegue comprimir os dados, ele consegue trabalhar com esses dados de uma forma bem interessante, para que ele não consuma tanto o processamento para trabalhar. Como esses dados não são tão acessados, eles vão instalar, mas eles estão comprimidos, então ele consegue trabalhar no formato de CodeData. Então essa que é a grande pegada desse cara.

**[04:32]** Então deixa eu mostrar aqui para vocês, por exemplo, de como ele poderia armazenar o tipo de dado, quando eu falei que o tempo vai passando. Então vamos imaginar que eu tenho uma tabela, como se eu tivesse um timestamp e o erro, e aí eu coloco o timestamp. Naquele timestamp eu tive 12 erros 500. Naquele timestamp eu tive 15, naquele timestamp eu tive 17. E agora a grande sacada aqui é o seguinte, quando você olha isso, você pensa quantos erros no final das contas ele teve, e daí a gente tende a querer somar 12 mais 15 mais 17, mas não é muito bem por aí.

**[05:21]** Essa que é a pegadinha. Ele está mostrando aqui que até o timestamp 30 tinha 12 erros, mas até entre o 12 e o 36, até o primeiro timestamp que termina com 30, até o segundo timestamp que termina com 36, entre o 12 e o 15, ele teve 3 novos erros. Entende? Porque ele vai acumulando essa informação. Entre o 36 e o 50 teve 17, ou seja, teve mais dois erros que acabaram acontecendo. Então quando a gente fala em tempos, nesse caso ele botou um contador ali e ele vai somando a quantidade de erros, e aí entre esses períodos você consegue ver quantos erros aconteceram, e aí ele consegue tomar essas informações para que a gente consiga realizar uma grande série de cálculos.

**[06:26]** Legal? Então agora vamos entender um pouco mais sobre as métricas no nosso próximo vídeo. Bora lá galera!

---

← [Arquitetura do Prometheus](../m03-prometheus/f309-m03-a07-arquitetura-do-prometheus.md) · [Tipos de métricas](../m03-prometheus/f309-m03-a09-tipos-de-metricas.md) →
