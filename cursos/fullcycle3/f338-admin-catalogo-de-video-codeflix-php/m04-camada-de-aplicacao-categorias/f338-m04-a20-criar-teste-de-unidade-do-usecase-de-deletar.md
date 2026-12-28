---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 20
titulo: "Criar teste de unidade do usecase de deletar categoria"
duracao: "07:44"
status: transcrita
conteudo_id: 7533
video_id: "fbba60fe-f8f1-45e1-a528-35ae97176bbe"
temas: []
---

# Criar teste de unidade do usecase de deletar categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Melhorar os testes de unidade do usecase de atualizar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a19-melhorar-os-testes-de-unidade-do-usecase-de.md) · [Criar implementação do usecase de deletar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a21-criar-implementacao-do-usecase-de-deletar.md) →

## Transcrição

**[00:00]** E agora então vamos finalizar nossos Use Cases que é da nossa camada de Application de categoria. São Use Cases bem simples. Deu bem pra você entender essa dinâmica de arquitetura limpa, respeitar camadas, definir responsabilidades e tudo mais. E agora a gente vai finalizar o nosso Delete. O Delete ele é bem interessante porque ele é praticamente o Update. Então se você fez as implementações da última aula, das últimas aulas, isso agora é fácil pra você. Você pode até pular, simplesmente depois ver o código-fonte e tá tranquilo, segue em paz. Também, da mesma forma que eu deixei como desafio na última aula, eu deixo nessa aqui. Se você não seguiu o desafio na última aula de implementar isso você mesmo, deixe agora como sugestão que você pause o vídeo, implementa e depois compara aquilo que eu fiz com o que você fez. É isso aí, então bora.

**[00:49]** Vamos começar sempre pelo teste. Nosso teste Use Case, então vamos usar aqui. Eu poderia até copiar lá do nosso Update, mas aqui eu vou fazer do zero pra evitar qualquer tipo de problema. Vou copiar aqui o Namespace. E esse daqui vai ser o Delete. Vou remover tudo aqui, deixar ele do zero. Import Test Case.

**[01:47]** Deixo ele com um nome bem simples. Então o que a gente vai fazer? Vamos entrar aqui novamente, do mesmo jeito que a gente fez antes. Nosso Use Case, vai receber um New Use Case, que você vai chamar Delete Use Case categoria em dash. Se você quiser criar essa classe lá, pode criar. Vamos criar agora os nossos mocks. O primeiro mock é o do Repositor. Eu vou explicar um pouco menos, eu vou ser mais direto ao ponto, porque a gente já viu isso tantas vezes e já está até bem embatido.

**[02:51]** Neste daqui, o que ele precisa ter? De método lá. O método FindById, que tem que retornar o próprio Entidade, então a gente tem que chamar a entidade também. E o método Delete, que vai retornar True ou Falso. Return True, para indicar que deu tudo certo. Depois você pode fazer um teste aqui para verificar se está fazendo o teste Delete ou True.

**[03:37]** Aí o outro você faz um teste Delete ou Falso, para testar o comportamento quando o nosso repositor manda diferentes status. Embora dê uma falha no Delete mesmo, o que o repositor vai fazer? Ele vai guspar um exception. E assim tem que ser. Erro 500, porque foi um erro 500, enfim. Com 404 aqui, ele vai retornar um exception. Tem que estourar mesmo. Ok, agora vamos marcar o nosso Entity. Aqui na Entity, o que eu vou passar?

**[04:31]** Vou passar o ID, então tem que crer esse ID. Eu vou copiar daqui, espero que você me perdoe. Se eu cortou do lugar certo, não foi do errado. Cuidado, aí você importa aqui. Importado o Package. Vou passar o ID e o Name. Perfeito. Aqui eu passo o meu repositor. E agora a gente tem que criar o nosso Mock do DTO. Esse DTO aqui, a gente até pode utilizar esse outro DTO que existe.

**[05:19]** Que é esse aqui. Esse aqui. Que é apenas o ID. Nesse caso aqui não tem problema, porque um dos princípios do SOLID é que algo não pode mudar por motivo diferente. É um princípio da classe. A classe não pode mudar por motivo diferente. Essa classe aqui, ela só vai receber o ID. Ela não vai mudar por algum outro motivo. Vamos ver os problemas utilizados aqui. A gente não está desrespeitando de forma alguma o SOLID. Mas já existe. Importo ela. Estou marcando o meu Input DTO. Faço o nosso Execute. E para a saída.

**[06:13]** Eu vou colocar o tipo de replano. Asserte InstanceOf. A instância tem que ser um DTO. O nosso DTO vai chamar. Deixar semelhante aos que a gente fez nos outros DTOs. E agora. Delete. Output. DTO. Nesse cara aqui. Ele vai dar uma propriedade simplesmente. Uma propriedade com o valor de boolean. Para indicar se foi deletado ou não. Então eu já posso fazer um teste aqui.

**[07:01]** Assert True. Para verificar se ele está com sucesso. Porque no caso que veja. Eu estou passando TRUE. Depois que você faz um outro teste. Para passar FALSE. Para verificar se realmente você fez um Assert FALSE. Só isso que você precisa mudar. Então aqui eu vou pegar. O nosso Response. E nesse Response. Eu vou ter lá uma propriedade. Chamada Success. Com o valor de TRUE caso deu certo. E FALSE caso não deu certo. Um Assert True. Perfeito. Então o nosso teste está pronto. Depois a gente vê os Spice e tudo mais. Mas aqui no geral é isso. Espero que tenham gostado. Até a próxima aula.

---

← [Melhorar os testes de unidade do usecase de atualizar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a19-melhorar-os-testes-de-unidade-do-usecase-de.md) · [Criar implementação do usecase de deletar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a21-criar-implementacao-do-usecase-de-deletar.md) →
