---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 9
titulo: "Tipos de métricas"
duracao: "07:58"
status: transcrita
conteudo_id: 7159
video_id: "a05d93a5-0a92-495b-8539-430015a7d49f"
temas: []
---

# Tipos de métricas

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Trabalhando com dados](../m03-prometheus/f309-m03-a08-trabalhando-com-dados.md) · [PromQL](../m03-prometheus/f309-m03-a10-promql.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente entendeu como que o Prometheus começa a trabalhar com o armazenamento, a gente teve uma ideia de como que ele trabalha com aquele contador, mas o nosso objetivo agora é entender quais são os principais tipos de métrica que ele consegue armazenar e que ele acredita. Se nós tivermos esses principais tipos de métrica, a gente consegue basicamente ter as informações que a gente precisar. Então vamos lá e eu quero falar pelo nosso primeiro tipo de métrica que o Prometheus tem, que é uma métrica chamada de counter. Então olha só galera, todas as vezes que a gente for falar para o Prometheus guardar uma informação, a gente vai ter que enquadrar essa informação nos quatro tipos de métrica que a gente quer que o Prometheus trabalhe. São quatro tipos somente para você saber. O primeiro tipo aqui é esse counter. O que esse counter faz no final das contas? Ele é um contador, ou seja, o valor dele é incremental, ele nunca vai ter decremento. Como assim? Número de visitas, então 100 pessoas acessaram o site. Tem como essa informação virar 99? Não tem, porque não tem como retirar um número de visitas. Aconteceu, aconteceu a informação. Então todas as vezes que a gente quer alguma informação que os dados só vão incrementando, a gente consegue trabalhar com o contador. No slide anterior, inclusive, eu mostrei para

**[01:44]** vocês o contador ali, conforme o tempo foi passando em relação ao erro e não tem como o erro diminuir. Por quê? Porque aconteceu o evento, não tem mais o que fazer, ele foi contabilizado. Então a gente trabalha com counter como valor incremental. O Prometheus consegue absorver as falhas no caso esse número tenha um reset. Então, por exemplo, vou imaginar que eu falo que eu tinha 100 visitas, aí teve um reboot no sistema, teve alguma coisa e ele perdeu que ele tinha 100 visitas. Então o que vai acontecer? Ele vai começar do 1, 2, 3 de novo. Mas como ele sabe que no evento anterior, na hora que ele tinha parado estava em 100, ele sabe da onde que ele tem que continuar. Então ele tem esses mecanismos para ele conseguir trabalhar. Então vamos lá. Quantidade de visita no site, quantidade de vendas, quantidade de erros que aconteceram, são informações que a gente pode ter para o contador. E agora a gente tem a segunda métrica que também é muito utilizada, que é a métrica de tipo gauge. O que essa métrica serve? Ela tem variação conforme o tempo passa. Então, por exemplo, nesse momento pode ter 10 pessoas assistindo esse vídeo. Daqui a pouquinho pode ter 11, daqui a pouquinho pode ter 5. Ou seja, esses dados variam o tempo todo conforme o tempo vai passando. Então, sempre quando você tem um dado que pode ficar mudando o tempo inteiro, você vai utilizar essa informação aí que é o gauge. Ou seja, eu tenho um dado que pode aumentar, que eu posso diminuir, eu

**[03:26]** posso estabilizar essa informação, eu tenho essa métrica com o gauge. Uma coisa bem interessante para você ver, por exemplo, quando você está trabalhando com gauge, é quanto de memória utilizada está no computador. Pode aumentar, pode diminuir, como está a CPU de um computador. Então, essa informação pode trabalhar. Quantidade de usuários online, quantidade de servidores ativos, a gente consegue ter. E aí a gente começa a ter um outro tipo de métrica bem interessante, que consegue fazer com que a gente tenha dados em uma dimensão e um formato de agregar as informações um pouco diferente. Esse dado aqui é o histogram. Para que serve ele? Quando a gente precisa distribuir dados que acontecem com um certo tempo. Então, por exemplo, ele pega amostras e baseado nessas amostras, ele consegue fazer os seus cálculos. Para que? Para que ele consiga plotar essa informação aí para a gente.

**[04:31]** O mais interessante é que, como a gente tem a frequência, ou seja, quanto tempo aquilo aconteceu naquele momento, isso é a frequência no final das contas, e a gente consegue pegar essas informações, a gente consegue pegar essas informações e agregar. Por exemplo, aqui eu tenho compras no site e eu tenho ali pessoas de 18 a 25 anos fizeram, sei lá, 15 compras. Pessoas de 26 a 35 fizeram, por exemplo, 26 compras. E a gente teve 46 ou acima de 50. Então, perceba, aquilo está acontecendo, mas ela aconteceu durante um período e durante aquele período eu consigo agregar aquelas informações baseadas nas propriedades. Então, se você olhar, eu tenho mais do que uma dimensão para conseguir olhar essa informação. Um outro cara que é muito parecido com o Instagram, mas o que eu vejo é que ele é realmente muito pouco utilizado, é o Summary. Basicamente, ele é muito similar ao Instagram, muito mesmo. Mas o que acontece? A principal diferença desse cara é que o que acontece? Quando eu vou, por exemplo, pegar informações do meu Instagram, o que acontece? Quem gera aquelas informações já todas calculadas para mim é o próprio Prometheus, é o servidor ali para mim.

**[06:05]** Mas, eventualmente, se eu quero tirar as minhas próprias conclusões, fazer os meus próprios cálculos para eu gerar as informações da forma como eu quero e tudo mais, eu posso utilizar o Summary, que ele vai trazer aquelas mesmas informações de forma mais bruta, para que eu faça o cálculo no meu client, no final das contas. Por isso que é muito mais comum a gente utilizar o Instagram. Quando você quer fazer aquela comparação de aproximação de valor, aí você pode pensar, por exemplo, se eu tiver as informações mais brutas, eu consigo aproximar valores, eu posso ter dados mais acurados, então vai depender muito para que você utiliza. De uma forma geral, eu vejo muito poucas pessoas utilizando o Summary e o Instagram é o que é mais utilizado. De forma geral, eu nunca utilizei, eu tenho que configurar as métricas utilizando o Summary, mas eu já fiz isso várias vezes utilizando, por exemplo, o Instagram. Então esse cara é o mais comum de a gente utilizar mesmo, mas é super importante eu falar desse camarada aqui.

**[07:19]** Legal? Aqui, tempo de duração de uma request, a gente consegue ter diversas informações de como a gente trabalha. Então é basicamente esse cara aqui. Show de bola, pessoal! Agora a gente sabe como o Prometheus funciona, a gente sabe que ele faz pool de informação, a gente sabe quais são os quatro tipos de métrica que ele utiliza, que ele trabalha com Time Series Database e a gente vai começando a entender um pouco melhor todo esse sistema. Então, vamos lá! Até o nosso próximo vídeo.

---

← [Trabalhando com dados](../m03-prometheus/f309-m03-a08-trabalhando-com-dados.md) · [PromQL](../m03-prometheus/f309-m03-a10-promql.md) →
