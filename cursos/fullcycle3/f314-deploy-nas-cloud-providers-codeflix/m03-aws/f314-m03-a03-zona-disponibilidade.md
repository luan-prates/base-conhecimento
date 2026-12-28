---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 3
titulo: "Zona disponibilidade"
duracao: "04:20"
status: transcrita
conteudo_id: 11587
video_id: "86d69fe1-7835-4048-aaff-d706194237b8"
temas: []
---

# Zona disponibilidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [Região](../m03-aws/f314-m03-a02-regiao.md) · [Zona local](../m03-aws/f314-m03-a04-zona-local.md) →

## Transcrição

**[00:00]** O que é uma zona de disponibilidade na AWS? Eu falei que região é um ponto no mundo onde a AWS tem infraestrutura. O que é uma zona de disponibilidade? A zona de disponibilidade é um datacenter da AWS. É um local onde a AWS tem realmente a sua infraestrutura. Tem ali os seus datacenters, tem ali os seus hardwares, tem lá servidores, locais de armazenamento, seus discos e por aí vai. Mas, puz, Fabrício, região não é o local onde eles atuam? Quantos datacenters, quantas zonas de disponibilidade a AWS tem em cada região?

**[00:45]** A AWS sempre trabalha com mais de uma zona de disponibilidade, mais de um datacenter em uma região. E ela tem uma regra muito importante. Entre uma zona de disponibilidade e outra, eu tenho uma distância de 100 quilômetros, pelo menos. Por quê? Porque dessa forma, com todas as zonas de disponibilidade se conectando, tendo essa conectividade entre os datacenters de uma determinada região, você consegue ter o que a gente fala de alta disponibilidade. Por que isso? Porque, digamos que você tenha só um datacenter em uma região. Caso aconteça alguma coisa com esse datacenter, acabou com toda a disponibilidade daquela região.

**[01:35]** Todas as soluções, as aplicações de todos os clientes que trabalham naquela região vão ficar fora do ar. E quando você atua trabalhando com diversos datacenters, tendo contingência, várias zonas de disponibilidade, tendo essa distância mínima de 100 quilômetros, você garante que, caso aconteça algo com uma zona de disponibilidade, você vai ter as outras zonas de disponibilidade, os outros datacenters funcionando e as aplicações, as soluções dos seus clientes vão conseguir rodar mesmo com uma zona de disponibilidade fora. Isso significa que, toda vez que você trabalhar com a AWS, você vai ter essa alta disponibilidade, essa resiliência?

**[02:22]** Não, porque para fazer isso, para que você consiga ter toda essa resiliência e alta disponibilidade, você precisa saber trabalhar com múltiplas zonas de disponibilidade. Mas, calma, você vai aprender isso aqui comigo, mas entende o seguinte, região é uma área da AWS onde ela tem infraestrutura, uma área do globo, uma área do mundo onde a AWS tem infraestrutura, a zona de disponibilidade é justamente esse datacenter, essa infraestrutura, ela sempre vai ter mais de uma zona de disponibilidade em cada região, a distância mínima entre essas zonas de disponibilidade é de pelo menos 100 quilômetros e todas elas se conectam entre si.

**[03:12]** Falo isso, mas a minha aplicação pode estar sendo executada em múltiplas regiões? Pode, se você tiver distribuição global, se você quiser ter uma disponibilidade maior ainda, uma resiliência maior ainda, você pode trabalhar com múltiplas regiões também, mas você tem que levar em conta que isso aumenta também complexidade, custo da sua solução de cloud, certo? Aqui no site você também consegue ver todas as zonas de disponibilidade disponíveis, por exemplo, se a gente vir aqui, deixa eu ver aqui, na América do Sul, a gente vem aqui no Brasil e vê, eu tenho três zonas de disponibilidade no Brasil, então você já sabe que eu tenho três datacenters da AWS no Brasil.

**[04:03]** Quando a gente fala em América do Norte, se eu vir aqui no Norte da Virgínia, que é o maior, eu tenho aqui seis zonas de disponibilidade. Então, toda vez que você vê zonas de disponibilidade, é um datacenter da AWS dentro de uma região.

---

← [Região](../m03-aws/f314-m03-a02-regiao.md) · [Zona local](../m03-aws/f314-m03-a04-zona-local.md) →
