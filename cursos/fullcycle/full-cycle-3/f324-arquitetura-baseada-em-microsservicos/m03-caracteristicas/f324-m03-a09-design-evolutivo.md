---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Características"
aula: 9
titulo: "Design evolutivo"
duracao: "04:32"
status: transcrita
conteudo_id: 9029
video_id: "ec3245e9-e1b0-4860-80c0-4187f527aca4"
temas: []
---

# Design evolutivo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Características](f324-m03-caracteristicas.md)

← [Desenhado para falhar](../m03-caracteristicas/f324-m03-a08-desenhado-para-falhar.md) · [Introdução a Resiliência](../m04-resiliencia/f324-m04-a01-introducao-a-resiliencia.md) →

## Transcrição

**[00:00]** Bom pessoal, e o nosso último ponto aqui é em relação a design evolutivo. Uma coisa aqui bem interessante que o Martin Fowler fala, ele fala o seguinte, toda vez que eu posso substituir, fazer o upgrade aqui do meu serviço, sem afetar o restante do meu sistema, significa que eu estou realmente conseguindo trabalhar com esses componentes. E quando eu trabalho com esses componentes, o nível de granularidade que eu quero dar no meu sistema, eu escolho. E uma coisa bem interessante também é que esse design pode evoluir da seguinte forma, eu posso pegar um sistema monolítico, quebrar uma parte, depois eu pego essa parte que foi quebrada e quebrar em outras partes.

**[00:46]** Ou algo bem interessante que ele cita bastante aqui é, muitas vezes você tem um produto que você quer utilizar somente num momento e depois jogar fora. Então isso acaba sendo muito mais simples quando você está trabalhando com micro serviços, porque você sobe uma nova caixinha, você sobe um novo componente, acabou o uso desse camarada, você joga fora, você não está afetando o core da sua aplicação, caso você fosse trabalhar com um sistema monolítico. Obviamente tem também aquelas vantagens de você não precisar fazer o build inteiro da sua aplicação, como a gente faz no sistema monolítico, você faz a mudança somente na parte que te interessa. Então olha só que interessante, ele coloca aqui, a grande sacada de componente é quando você pode substituir e fazer o upgrade.

**[01:38]** E isso consegue principalmente ser útil quando você não afeta os outros usuários, os outros sistemas. Então não é nada a gente fazer um upgrade e quebrar a compatibilidade com os outros consumidores ou qualquer coisa desse tipo. Isso é muito importante, e uma coisa extremamente importante que a gente não pode esquecer, se você repetitivamente tem que mudar dois serviços para subir uma feature, significa que provavelmente esses dois serviços deveriam ser mergeados. Galera, pense o seguinte, se você está trabalhando com microserviços e para você subir uma feature aqui você tem que fazer modificações em outros microserviços, significa que existe uma dependência muito grande entre eles.

**[02:37]** Então ou você desfaz essa dependência, ou você gruda esses serviços, porque essa história de dependências entre microserviços significa monolito distribuído, você tem o pior dos mundos. Então eu conheço muitos casos realmente de sistemas que quando o cara quer subir uma feature nesse, eu tenho que subir outros dois sistemas, outros dois outros microserviços, porque ele tem uma dependência muito forte. Então um design evolutivo é um design que você consegue evoluir outros sistemas, outras partes dos sistemas, sem ter que mexer no sistema principal, ou sem ter que mexer em outros sistemas.

**[03:24]** Então essa é a grande sacada, então vamos pensar sempre em design evolutivo. Pessoal, eu tinha esquecido de colocar um quadradinho naquela hora dos produtos e não projetos, e eu vou rearrumar aqui só para ajustar da seguinte forma, eu vou colocar aqui, vou colocar esse aqui, vou colocar esse aqui, e vou colocar esse cara aqui, legal? E aí a gente tem aqui as nossas nove características que são citadas no artigo do Martin Fowler. Galera, eu sei que é falação para caramba, mas não tem jeito. Se você quer ter fundamento, não quer fazer besteira no dia a dia, você tem que entender essas paradas.

**[04:14]** Não adianta sair criando software de qualquer jeito e falar que trabalha com microserviços. Fundamento é importante e é por isso que eu prefiro dar esse fundamento aqui para você antes de a gente desenvolver qualquer tipo de código. Um grande abraço e até o nosso próximo vídeo.

---

← [Desenhado para falhar](../m03-caracteristicas/f324-m03-a08-desenhado-para-falhar.md) · [Introdução a Resiliência](../m04-resiliencia/f324-m04-a01-introducao-a-resiliencia.md) →
