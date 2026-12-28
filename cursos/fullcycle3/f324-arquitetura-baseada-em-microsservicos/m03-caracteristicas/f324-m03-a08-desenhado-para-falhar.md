---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Características"
aula: 8
titulo: "Desenhado para falhar"
duracao: "03:48"
status: transcrita
conteudo_id: 9028
video_id: "e2a27ba6-160b-4be9-8fb7-4f5214a7a3d0"
temas: []
---

# Desenhado para falhar

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Características](f324-m03-caracteristicas.md)

← [Automação de infraestrutura](../m03-caracteristicas/f324-m03-a07-automacao-de-infraestrutura.md) · [Design evolutivo](../m03-caracteristicas/f324-m03-a09-design-evolutivo.md) →

## Transcrição

**[00:00]** Galera, como a gente está num ecossistema de microsserviços, e o que acontece? Muitas vezes a gente tem uma certa dependência de outras aplicações, ou mesmo a sua própria aplicação não está conseguindo pegar dados de outras, ou a sua aplicação está sendo muito requisitada e você tem que dar um jeito de fazer com que a sua aplicação não caia, porque sempre no dia zero você tem que pensar em resiliência, inclusive a gente vai falar bastante sobre resiliência nesse módulo, mas o grande ponto que você tem que pensar no dia zero é, esse meu sistema em algum momento vai dar um problema, então você tem que pensar no plano A, no plano B, no plano C, no plano D, para que o seu microserviço minimamente funcione nas piores condições.

**[00:57]** Eu vou dar um exemplo, e se o seu sistema de mensageiria cair, e se o microserviço que você faz uma consulta de uma API REST cair, e se um monte de gente começar a fazer um monte de consulta em você e você está querendo cair? Então perceba que tem N situações que você tem que prever para que você consiga manter ao máximo o seu microserviço no ar, não tem jeito galera, todo sistema vai falhar em algum momento, o grande ponto é saber quando, então quando isso acontecer você tem que estar preparado, e hoje em dia infelizmente eu sei que não tem jeito, a gente cria o nosso sistema pensando só em uma única situação, que você faz a chamada, você tem a resposta, que você recebe os dados do sistema de mensageiria num padrão correto, que ninguém vai detonar o seu microserviço de requisição, que você não vai ter problema de rede, que o seu banco de dados vai estar no ar, então quando todas essas coisas puderem acontecer, é nesse momento que você tem que estar preparado, e é por isso que você tem que desenhar o seu microserviço pensando nesses pontos, e é exatamente isso que o Martin Fowler fala, design for failure, ou seja, desenhe o seu microserviço pensando que esse camarada vai falhar, inclusive ele coloca aqui algo bacana, uma sugestão do lado, falando sobre circuit breaker, a gente vai falar sobre isso também, são formas de você conseguir garantir resiliência,

**[02:41]** para você não acabar com o microserviço do vizinho, mas também para o microserviço não derrubar o seu microserviço, então a gente tem que tomar muito cuidado, então vamos desenhar sempre o nosso microserviço para falha, então vamos lá, nosso microserviço precisa ser desenhado para falhar. Galera, olha só que legal, no final das contas a gente tem tanto texto, mas olha só que interessante, se a gente pegar esse documento aqui, migração, quais são os pontos que eu tenho que pensar, quais são as características que a gente tem que pensar na hora de criar um microserviço, então a ideia aqui, apesar de ter muita teoria até agora, a gente falou para caramba até agora, acredite que esses conceitos vão ficar na sua cabeça, você pode rever para conseguir te ajudar no dia a dia a lembrar de pontos na hora que você está desenvolvendo aí o seu sistema, legal?

**[03:39]** Então desenhe o seu microserviço para falhar, isso aí vai fazer muita diferença no dia a dia, fechou? Então é isso aí.

---

← [Automação de infraestrutura](../m03-caracteristicas/f324-m03-a07-automacao-de-infraestrutura.md) · [Design evolutivo](../m03-caracteristicas/f324-m03-a09-design-evolutivo.md) →
