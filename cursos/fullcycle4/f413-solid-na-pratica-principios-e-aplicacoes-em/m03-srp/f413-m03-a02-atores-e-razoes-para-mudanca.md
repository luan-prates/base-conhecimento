---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 2
titulo: "Atores e razoes para mudança"
duracao: "07:02"
status: transcrita
conteudo_id: 15413
video_id: "31087770-2f0e-457d-bb57-84166279527d"
temas: []
---

# Atores e razoes para mudança

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [Entendendo de verdade o SRP](../m03-srp/f413-m03-a01-entendendo-de-verdade-o-srp.md) · [Atores como stakeholders e como componentes](../m03-srp/f413-m03-a03-atores-como-stakeholders-e-como-componentes.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou sobre o nome do princípio e o grande problema que a gente tem de conseguir entender essas nuances. Então, vamos entender um pouco essas definições, principalmente aquilo que tem a ver com um único motivo para mudança. E para que você consiga entender isso, a gente tem que pensar em algo que a gente chama de atores. Então vamos entender essa história de atores. Um ator pode ser uma pessoa, um grupo ou um sistema que requisita mudanças no software. Diferentes atores, como usuários finais, gestores de produtos, equipes de negócio e desenvolvedores, eles podem ter necessidades diferentes, tá?

**[00:53]** Então, toda vez que você pensa em um ator, são pessoas que têm necessidades diferentes, são pessoas, stakeholders, não interessa se é uma pessoa humana ou não, né? A gente está falando em necessidades diferentes, em escopos que acabam sendo diferentes. Agora, o que é uma razão para mudança? E é aí que está o grande ponto. Uma razão para mudança representa os diferentes stakeholders ou os atores que podem exigir modificações que acabam refletindo na mudança em uma mesma classe. Então, o que eu estou querendo dizer é que se tem a área de produto querendo um recurso, e esse recurso tem que ser implementado ou ele está implementado em uma determinada classe, e daí tem uma área do financeiro que precisa de uma mudança no sistema.

**[01:49]** E essa mudança também tem que ser feita dentro daquela determinada classe, por exemplo. Eu estou falando de classe aqui, pode ser componente, não interessa. A gente já consegue perceber que nós temos perspectivas diferentes para mudar o mesmo arquivo. A realidade é essa. Então, o que acontece? Quando a gente tem esse impacto nessa multiplicidade de atores, o que acontece? Que a mudança que a gente faz para atender um ator, pode impactar na funcionalidade de outro ator, gerando então uma fragilidade no código. É como se cada ator, naquele momento, eles tivessem conflitos de interesse, e na realidade é exatamente isso.

**[02:40]** Quando a gente está falando em diversos stakeholders, a gente está falando em conflitos diferentes, em conflitos de interesse. Vamos imaginar que eu estou na minha área de produto e eu quero ter detalhes de todos os detalhes do meu produto e como que esse meu produto vai ser gerenciado. Se eu estou na área financeira, eu estou querendo ver o escopo mais de números daquele produto. Mas, eventualmente, aquilo que eu quero ver, a pessoa de produto, especificamente, ela não precisa ter. Ou algum recurso que a pessoa de produto tem, mas que o financeiro não precisa ter. Agora, pensa que esses recursos, se eles estiverem dentro da mesma classe, significa que se eu mudar algo pra área de produto, a área de financeiro pode sofrer.

**[03:31]** Então, a grande sacada é quando nós estamos falando de uma classe, a gente tem que entender que aquela classe ela tem que atender apenas um ator. Se ela for atender mais de um ator, significa que ela tem que atender apenas um ator. Se ela for atender mais de um ator, significa que ela tem muita responsabilidade. Então, a questão aí não é se a minha classe faz as quatro operações. Porque se essas quatro operações forem importantes para um mesmo ator, eu não vou ter conflito de interesse. Então, ela pode fazer essas quatro coisas. O problema é quando eu tenho outros atores que têm outras necessidades e vão fazer com que essa minha classe sofra mudanças podendo afetar os outros, tá? Então, múltipla responsabilidade vem de múltiplos autores.

**[04:25]** Mas eu também não estou dizendo que uma classe deve fazer tudo de produto. Todas as operações. Porque você vai começar a perceber que até mesmo as operações que são utilizadas dentro de uma própria classe, ela tem os seus próprios atores. Vamos imaginar, eu como desenvolvedor, eu preciso salvar dados no banco de dados. Então, a minha necessidade é mudar dados no banco. Se a minha classe de produto ela precisa apenas trabalhar com produtos, mas ela não tem aquele ator que precisa de mudança no banco de dados, eu não vou adicionar necessidade de salvar coisas no banco de dados dentro daquela classe.

**[05:22]** Por quê? Porque a necessidade de salvar dados no banco é uma, a necessidade de fazer uma fórmula matemática é outra, a necessidade de imprimir um relatório num formato é outro. Então, perceba que até mesmo dentro do código, os atores existem. Então, quando a gente fala em ator também eu não estou querendo dizer para você que é só uma pessoa o ator normalmente ele tem uma intenção muito clara então se a minha responsabilidade é salvar coisas no banco de dados e se a minha classe ela precisa salvar dados no banco e ao mesmo tempo gerar um relatório, provavelmente eu, como ator de desenvolvimento querendo persistir os dados, sou diferente do ator que está precisando ver aqueles dados em um determinado formato.

**[06:18]** E aí a gente começa a pegar os próprios conflitos que acontecem dentro do próprio sistema. Porque se a gente tomar cuidado, se a gente não tomar cuidado também, na hora que a gente fala de atores, a gente apenas está pensando em áreas da empresa. E a gente tem que entender que as áreas do software e as necessidades do software também podem ser representadas por atores. Beleza? Então, espero que isso tenha ficado claro aqui pra vocês. Eu vou trazer alguns exemplos bem simples, mas depois a gente vai colocar a mão no código pra que a gente consiga trazer essas nuances claras de quebras do Single Responsibility Principle. Vamos nessa.

---

← [Entendendo de verdade o SRP](../m03-srp/f413-m03-a01-entendendo-de-verdade-o-srp.md) · [Atores como stakeholders e como componentes](../m03-srp/f413-m03-a03-atores-como-stakeholders-e-como-componentes.md) →
