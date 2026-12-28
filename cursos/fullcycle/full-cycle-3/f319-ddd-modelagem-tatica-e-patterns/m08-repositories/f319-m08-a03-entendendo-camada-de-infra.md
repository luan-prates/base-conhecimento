---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Repositories"
aula: 3
titulo: "Entendendo camada de Infra"
duracao: "07:20"
status: transcrita
conteudo_id: 7796
video_id: "f516b930-4029-4d4c-996a-ec685c49c22c"
temas: []
---

# Entendendo camada de Infra

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Repositories](f319-m08-repositories.md)

← [Definindo Interface](../m08-repositories/f319-m08-a02-definindo-interface.md) · [Configurando sequelize](../m08-repositories/f319-m08-a04-configurando-sequelize.md) →

## Transcrição

**[00:00]** Bom, pessoal, eu acredito que você deva ter percebido que a gente criou um repositório e uma base de um repositório muito genérico aqui. Eventualmente, como a gente trabalha com diversos tipos de agregado, cada agregado aqui pode ter uma necessidade bem específica. Então por que não criar uma interface também por agregado para que você consiga colocar suas próprias peculiaridades ali? Então é por conta disso que eu vou fazer o seguinte, eu vou criar aqui, por exemplo, um repositório, uma interface aqui para a gente chamada de product repository.interface.ts e aqui nesse camarada aqui a gente vai fazer algo um pouquinho diferente.

**[00:54]** A gente pode dar aqui um export default interface, aí eu posso chamar um product repository interface, mas aqui a gente vai fazer algo diferente. Eu vou dar um extends repository interface aqui pra gente, tá vendo? E esse repository interface, deixa eu apenas dar um import aqui pra gente, tá? E esse repository interface, o T, lembra o T que a gente estava falando aqui da Generic? Eu vou passar aqui a minha entidade aqui de product, porque é a entidade que ele vai receber. Legal? Então se você perceber agora, o que eu estou fazendo?

**[01:40]** Eu estou criando um repositório específico para product e eu estou aproveitando o uso de Generics para facilitar a minha vida aqui. E agora, se eu quisesse aqui, eu poderia criar, por exemplo, um find by name específico de produto, por exemplo, dados que eu queira recuperar de produtos que só faça sentido no contexto de produto, legal? Nesse caso aqui, a gente não vai fazer isso. Eu vou deixar dessa forma, mas pelo menos está muito claro aqui pra gente que nós temos aqui na nossa frente esse caso, legal? Agora que eu já tenho esse cara aqui, nesse momento a gente está no momento de decisão, tá?

**[02:30]** Por quê? Porque agora a gente sabe que o nosso domínio, ele tem uma definição muito clara que caso ele precise recuperar qualquer dado de qualquer lugar, ele tem essa guideline que nesse caso é a nossa interface. Por outro lado, obviamente a gente precisa da implementação concreta do nosso repositório pra gente trabalhar com banco de dados, legal? E é aí nesse nosso caso que você vai perceber que a gente vai começar a entrar nessa jogada, legal? E qual que é essa jogada? Nesse caso aqui, tá, pessoal? Você pode chamar com o nome que você quiser, mas a grande sacada aqui é você ter claro pra você, vamos dizer aqui, crystal clear, vamos dizer, que agora a gente está entrando em uma nova camada, não é mais uma camada de domínio, mas ela é uma camada específica pra falar com caras que estão fora do nosso domínio, com conexões externas ao nosso sistema.

**[03:28]** E nesse caso aqui, tá, eu vou criar uma pasta chamada de infrastructure, opa, não tá rolando aqui, vamos lá, agora sim, infrastructure, tá? O que que essa pasta faz? Quando eu olhar no meu sistema, tá, eu vou olhar e vou falar, isso aqui é domínio, isso aqui é infraestrutura, o que que é infraestrutural que fala externo, fala com banco de dados, consulta API, né, ele consegue falar com qualquer coisa, né, e nessa camada de infraestrutura, o que que eu posso ter nesse momento? Eu posso ter, inclusive aqui, a minha implementação do meu repository, legal?

**[04:15]** E nessa implementação do meu repositório, né, eu posso agora criar o arquivo, sei lá, o create realmente ele vai acessar um banco de dados e vai criar esse banco de dados. Porém, novamente, o que que vai acontecer? A camada de infraestrutura, de forma geral, ela também pode ser expressiva, por quê? Porque nessa camada, vamos pensar o seguinte, como que eu vou falar com o banco de dados? Eu vou utilizar SQL puro? Eu vou utilizar algum RM? Vamos imaginar que eu preciso enviar um e-mail, qual provedor de e-mail eu vou utilizar? Então se você perceber, até isso a gente acaba tendo adaptadores, tá? Então nesse caso, pra deixar o mais claro possível, e lembrando galera, tá?

**[05:00]** Não existe regra, tá? Quando a gente vai trabalhar com pastas ou qualquer coisa desse tipo, inclusive se você vê os livros aí que a gente tem, cada livro trabalha de uma forma, o grande ponto é que o conceito esteja muito claro aí na cabeça do desenvolvedor, tá? E aí nesse caso, o que que eu vou fazer? Nesse caso aqui, é uma opção minha, eu vou criar uma pasta aqui chamada DB. Então se eu pensar em infraestrutura banco de dados em si, eu vou pensar em como que eu consigo trabalhar especificamente com um banco de dados, ou alguma implementação, ou alguma coisa desse tipo, eu poderia chamar de URM, ou poderia chamar com qualquer nome que eu quisesse. Nesse exemplo que a gente vai trabalhar aqui, na nossa aplicação, eu vou utilizar um RM específico, tá?

**[05:51]** E nesse RM a gente vai utilizar o SQLite, que é uma ferramenta que normalmente qualquer pessoa que trabalha com Node normalmente acaba trabalhando, tá? E aqui é o seguinte, no nosso SQLite, você vai perceber que ele vai ter vários modelos e que cada modelo, ele vai falar com uma tabela do banco de dados, porque ele vai fazer um mapeamento relacional ali com a gente, tá? Então o que que eu vou fazer? Pra deixar isso cada vez mais expressivo, eu vou criar aqui uma pasta chamada model, e dentro dessa pasta eu vou criar os modelos específicos do SQLite. Então perceba galera, uma coisa, tá?

**[06:38]** Toda essa minha organização de domínio, que tem a sua estrutura, que tem os seus agregados, que tem seus objetos de valor. Aqui já é uma implementação concreta, que eu vou seguir as regras do meu RM, eu não vou brigar com o meu RM aqui. Aqui quem manda é o meu RM, o importante é que na hora que a gente for trabalhar, a gente consiga fazer que a resultante dessas coisas sejam nossos próprios agregados, legal? Então esse é o nosso ponto. Próximo vídeo, o que que a gente vai fazer? A gente vai fazer a configuração básica aqui do SQLite, pra gente ver tudo funcionando, beleza? Um grande abraço aí pra você, e até o nosso próximo vídeo.

---

← [Definindo Interface](../m08-repositories/f319-m08-a02-definindo-interface.md) · [Configurando sequelize](../m08-repositories/f319-m08-a04-configurando-sequelize.md) →
