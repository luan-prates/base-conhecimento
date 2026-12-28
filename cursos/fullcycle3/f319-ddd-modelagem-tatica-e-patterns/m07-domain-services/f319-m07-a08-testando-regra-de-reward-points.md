---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Services"
aula: 8
titulo: "Testando regra de reward points"
duracao: "02:55"
status: transcrita
conteudo_id: 7699
video_id: "82c7b9d3-94ab-4478-8598-06721d56eac3"
temas: []
---

# Testando regra de reward points

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Services](f319-m07-domain-services.md)

← [Implementando programa de rewards](../m07-domain-services/f319-m07-a07-implementando-programa-de-rewards.md) · [Introdução aos Repositórios](../m08-repositories/f319-m08-a01-introducao-aos-repositorios.md) →

## Transcrição

**[00:00]** Meu povo, seguinte, eu tava pensando aqui, tá? E tá tudo bem em relação a esse nosso order service que a gente fez, né? Ele consegue inclusive validar essa nossa regra de negócio dos nossos reward points, e tá perfeito. Mas se você pensar bem, essa pegada toda de reward points, ela também é de responsabilidade do customer. O customer, ele tem que se validar toda a hora. Então, como é que eu consigo garantir que quando um customer é novo, ela começa com zero? Como que eu consigo garantir que toda vez que eu dê um adicionar, né, novo reward point, ele está realmente adicionando? Então, eu resolvi gravar esse vídeo somente pra gente criar um teste aqui, somente pra ficar certinho em relação a isso, tá? Então, olha aqui ó, should add reward points. Vamos ver aqui, galera. Vamos ver se esse cara, se tá tudo certo, o que esse nosso copalho está fazendo. Então, vamos lá. Eu vou colocar, é, should add reward points, tá bom, né? Should add reward points. Eu acho que o nome tá legal.

**[01:14]** Eu vou criar um claim, um customer com ID 1, vou, mas aqui eu vou fazer o seguinte, tá? Aqui eu vou fazer o seguinte, eu vou dar um expect nesse momento que o reward point do cara é zero, tá? Somente pra ver se ele está inicializando. Depois, o que que eu vou fazer? Eu vou adicionar 10 pontos e vou esperar e vou verificar realmente se ele tem 10 pontos. E depois, eu vou adicionar mais 10 pontos e agora esse cara tem que estar com 20 pontos aqui pra gente, tá? Só pra gente garantir que inicializou correto e ele tá somando corretamente na hora que a gente acaba colocando aqui o valor. Eu acho que sempre vale, às vezes, realizar diversas interações assim, porque daí você garante que está somando, porque se ele começa com zero, ok. Quando eu adiciono 10, pode ser que ele tivesse substituindo zero por 10, mas quando eu mando adicionar 10 novamente, aqui a gente vai ter certeza que ele somou 10 com 10, tá? Então isso aqui eu acho que é bem interessante, vale a pena a gente testar e eu só queria botar isso aqui em teste pra ver se está tudo certo realmente aqui, legal? Só mais um testezinho pra todo mundo ficar feliz e muito mais tranquilo em relação a isso.

**[02:37]** Show de bola, então ele conseguiu passar esse camarada, então agora a gente está um pouco mais tranquilo em relação a essa parte de nossos Rewards. Maravilha, galera? É só isso mesmo que eu queria adicionar aqui nesse vídeo. Abração!

---

← [Implementando programa de rewards](../m07-domain-services/f319-m07-a07-implementando-programa-de-rewards.md) · [Introdução aos Repositórios](../m08-repositories/f319-m08-a01-introducao-aos-repositorios.md) →
