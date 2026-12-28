---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Repositories"
aula: 1
titulo: "Introdução aos Repositórios"
duracao: "07:13"
status: transcrita
conteudo_id: 7794
video_id: "ec145527-10da-40b9-ba9d-58ffb8cbbe4a"
temas: []
---

# Introdução aos Repositórios

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Repositories](f319-m08-repositories.md)

← [Testando regra de reward points](../m07-domain-services/f319-m07-a08-testando-regra-de-reward-points.md) · [Definindo Interface](../m08-repositories/f319-m08-a02-definindo-interface.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Neste vídeo aqui a gente vai falar sobre repositórios, um dos padrões mais conhecidos e que eventualmente você até já chegou a utilizá-lo para que nós possamos falar com a nossa camada de dados, independente do tipo de banco de dados. Então vamos tentar entender melhor para que serve esse cara, em qual caso a gente deve utilizar, em qual caso a gente não deve utilizar e então vamos nessa meu povo, vamos lá falar sobre repositórios aqui no DDD, beleza?

**[00:45]** Então é o seguinte meu povo, repositório, um repositório comum se refere a um local de armazenamento, geralmente considerado um local de segurança ou preservação dos itens nele armazenados. Quando você armazena algo em um repositório e depois retorna para recuperá-lo, você espera que ele esteja no mesmo estado que estava quando você colocou lá. Em algum momento você pode optar por remover o item armazenado no repositório. Bom, o que o Vernon está querendo dizer aqui para a gente pessoal? Que um repositório é um local basicamente onde você vai armazenar esses dados, mas mais importante do que armazenar esses dados, significa que quando você pegar esses dados de volta, esse dado vai ter que estar exatamente da forma como você colocou lá.

**[01:47]** Parece uma parada óbvia, mas na realidade não é. E o porquê que eu estou dizendo isso? Porque normalmente quando a gente trabalha com repositórios, você vai perceber que a gente trabalha com agregados para a gente poder persistir esses dados no banco de dados. E quando você está trabalhando com agregados, a gente não está necessariamente fazendo um mapeamento de tabela ou qualquer coisa de banco de dados, a gente simplesmente tem um objeto, a gente vai querer que aquele objeto seja persistido no banco de dados. Mas como a gente falou sempre, um agregado não necessariamente tem apenas uma entidade, um agregado pode ter diversas entidades e ele pode ter também diversos objetos de valor.

**[02:34]** Então se você perceber, um agregado não tem nada a ver com uma tabela de banco de dados. Uma tabela de banco de dados não deveria querer representar uma tabela de banco de dados. Inclusive, existem outros padrões que nesse caso servem melhor. Se por algum motivo você precisar fazer uma relação sempre de um para um, em relação a tabela de banco de dados, eventualmente você trabalhar com data, access objects, um DAO, seria até uma melhor situação inclusive do que você trabalhar com o repositório em si. Agora a grande sacada que você tem que pensar é, no momento que você bota um agregado ali dentro do repositório para persistir, quando você quiser retornar esses dados, o agregado tem que estar exatamente no mesmo estado como ele estava antes.

**[03:31]** Então não é uma questão de inserir os dados e apenas recuperar, é inserir os dados de uma forma que quando eu for recuperar o meu agregado esteja sempre consistente, a todo momento. Essa é uma regra preciosa do DDD. A gente tem uma outra definição aqui quando a gente está falando também com o próprio Vernon. Olha só que coisa interessante que ele fala aqui para a gente. Esses objetos são semelhantes a coleções sobre persistência, todo agregado persistente terá um repositório, de um modo geral existe uma relação um para um entre um tipo de agregado e um repositório.

**[04:22]** Pessoal, eu não sei se em algum momento você já trabalhou com repositórios na vida, mas para mim foi sempre muito comum ver em projetos de DDD, inclusive no passado eu também cometi esse mesmo erro, que no final das contas você estava querendo fazer a relação entre um repositório para uma entidade. Então para cada entidade que eu tinha, eu tinha um repositório, mas na realidade raramente você vai ter uma situação dessa forma. Qual é a situação que você vai ter no final das contas? Você vai ter um agregado por repositório e essa definição acaba mudando completamente tudo.

**[05:07]** E o porquê que eu estou dizendo isso? Porque nesse caso eu posso ter, por exemplo, a ordem de serviço e itens, correto? Eu não vou criar um repositório para order e um outro repositório para item. Eu vou criar um único repositório chamado order repository, por exemplo, e já está implícito que o item faz parte desse repositório, porque eles estão dentro do mesmo agregado. Então a dica que eu quero sempre dar aqui para você, comece a implementar os repositórios em último, a gente vai levando isso, empurrando com a barriga, porque a gente pode trabalhar com interfaces, a gente vai conseguir tomar decisões que no momento que você está mapeando inclusive o domínio, não faz sentido você querer pensar ainda no momento, você pode postergar alguns tipos de decisão.

**[06:09]** De uma forma geral, o padrão repositório não tem nada de mais assim, basicamente ele tenta representar coleções, e essas coleções vão estar armazenadas no banco de dados para que quando você recuperar você tenha essa coleção na sua mão, mas no formato dos seus agregados. Maravilha, pessoal? Então essa que é a ideia principal do repositório, eu acho que vai ficar mais claro quando a gente colocar agora aqui na mão na massa e fazer essa implementação. Eu já falo para você, essa implementação, apesar de ela não ser complexa, ela vai dar um trabalhinho para a gente, porque a gente vai trabalhar aí, a gente vai ter que criar bastante arquivos, vai ter que criar bastante testes aqui para você, beleza?

**[06:59]** De uma forma ou de outra, está aí essa pegada que a gente está falando sobre repositório. Espero que você tenha entendido, mas eu acho que na prática a gente vai conseguir consolidar melhor esse conhecimento. Vamos nessa então, pessoal!

---

← [Testando regra de reward points](../m07-domain-services/f319-m07-a08-testando-regra-de-reward-points.md) · [Definindo Interface](../m08-repositories/f319-m08-a02-definindo-interface.md) →
