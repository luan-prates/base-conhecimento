---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design Patterns na Prática - Gang of Four e Aplicações Reais"
modulo: "Padrões criacionais"
aula: 1
titulo: "Fundamentos do Singleton"
duracao: "07:15"
status: transcrita
conteudo_id: 15569
video_id: "eafb7cc5-20fd-45af-a51c-a1ffcf2636d6"
temas: []
---

# Fundamentos do Singleton

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design Patterns na Prática - Gang of Four e Aplicações Reais](../f414-design-patterns-na-pratica-gang-of-four-e.md) › [Padrões criacionais](f414-m02-padroes-criacionais.md)

← [Conhecendo todos os padrões](../m01-fundamentos-de-design-patterns/f414-m01-a09-conhecendo-todos-os-padroes.md) · [Desenvolvendo sistema de Cache](../m02-padroes-criacionais/f414-m02-a02-desenvolvendo-sistema-de-cache.md) →

## Transcrição

**[00:00]** Bom pessoal, então agora a gente vai para o nosso primeiro design pattern, que é o singleton, tá? Então a gente tem que entender primeiramente que o singleton, ele é um design pattern criacional, ou seja, ele resolve problemas para a gente poder criar novos objetos de uma forma bem eficiente, tá? Agora, novamente, como eu sempre falo, um design pattern design pattern só existe para resolver um determinado problema e nesse caso, o problema para ser resolvido do singleton é o seguinte que sem o controle adequado, múltiplas instâncias de um objeto podem causar problemas como desperdício de recursos, inconsistência de estado concorrência descontrolada e complexidade desnecessária. O que isso significa?

**[00:47]** Que todas as vezes que eu crio um objeto, esse objeto a ser criado, muitas vezes ele pode querer ser utilizado de forma global no sistema. Por exemplo, a gente abrir uma conexão com um banco de dados. Quando isso acontece, o que a gente pensa no final das contas? Que eu preciso apenas desse único objeto, porque se toda vez que eu criar uma nova conexão, ou seja, um novo objeto, eu vou sair duplicando essas conexões, eu vou ter problema no final das contas. Mesma coisa de um sistema de cache. Imagina que eu crio uma instância de um cache e depois eu começo a armazenar os dados desse cache ali. Então, isso eu tenho um, como que eu posso dizer, um estado daquele objeto.

**[01:33]** Se eu crio, sem querer ou de alguma forma, uma nova instância, eu vou ter problemas de estado, porque eu vou ter caches guardados em objetos diferentes, por exemplo. Então, qual que é a solução que o Singleton traz aí para a gente? Ele garante que uma classe vai ter sempre apenas uma única instância e fornece um ponto global de acesso a essa instância. Então, como que a gente faz isso normalmente? A gente cria, basicamente, essa classe com um construtor privado impedindo que a gente dê um new numa nova instância, beleza? Ou seja, se eu não consigo dar um new, o que vai acontecer? Eu não vou conseguir criar uma nova instância a partir de um construtor privado. Segundo ponto é a gente cria um método público estático que retorna apenas uma única instância dessa classe, ou seja, toda vez que eu chamar um método, ele vai verificar se existe já uma instância criada, se existir, ele traz essa instância, se ele não existir, o que ele vai fazer?

**[02:32]** Ele vai retornar uma nova instância pra gente. E aí, ele vai garantir sempre que essa instância vai ser utilizada. Então, em tese, a gente não tem como criar, mesmo que a gente queira, dois objetos diferentes, independentes, baseados numa mesma classe. Então, exemplos, inclusive, a gente vai fazer exemplo prático aqui. Mas um exemplo bem claro é o gerenciamento de conexão com banco de dados, serviço de logs, cache compartilhado, configurações globais de uma aplicação, manipulação de filas, tá? Então, tudo isso, no final das contas, é muito importante que, na maioria das vezes, a gente tenha apenas um objeto pra gente não ter chance de nós sairmos instanciando e gerarmos problemas ali de estado, ou até mesmo saindo criando um monte de objetos de forma desenfreada, tá?

**[03:25]** Então, eu vou trazer aqui pra gente um exemplo simples do Singleton e depois a gente estressa mais um outro exemplo usando o nosso editor, beleza? Então, vamos nessa. Seguinte, então, vamos lá, a gente tem o problema que, nesse caso, sem o padrão do Singleton, cada vez que uma instância de uma classe database connection é criada, né um novo objeto é criado na memória e as instâncias aí nesse caso, conexão 1 e conexão 2, elas são totalmente independentes, cada um com seu próprio estado e consumindo os recursos separadamente, então se você olhar ali, eu tenho uma conexão, uma classe simples de conexão com banco de dados que tem uma conexão ali de string e tudo mais, e eu tenho o meu construtor, que toda vez que eu dou um new, ele vai fazer essa conexão ali pra mim. Então, eu dei um connect, ele vai se conectar com o banco de dados. Então, se você olhar aqui abaixo, né, você vai perceber que eu tenho uma variável dando um new database connection e eu tenho uma segunda variável de conexão 2 criando um novo new database connection.

**[04:31]** Se eu for fazer uma verificação da conexão 1 e a conexão 2, a gente vai perceber que esses objetos são diferentes. Então, nesse momento, eu realizei através de dois objetos, duas conexões com bancos de dados e normalmente nesse caso eu trabalhar apenas com um único banco de dados já uma única conexão, na maioria das vezes isso já vai ser mais do que suficiente para resolver a minha aplicação e eu evito ficar abrindo um monte de conexão e como é que a gente resolve aí nesse caso o nosso problema nós temos nesse caso o nosso problema? Nós temos, nesse caso, criando uma classe usando o padrão singleton. Então, se você perceber, eu tenho aqui um objeto, uma propriedade estática aqui de database connection, certo?

**[05:21]** A minha string de conexão. E se você perceber, a grande questão tá aqui, ó. O nosso construtor ele é privado, ou seja, eu não vou dar um new nessa classe nunca. E aí, eu tenho um método estático, normalmente, né, por convenção a gente chama ele de get instance. E o que que ele faz no final das contas? Ele verifica se essa propriedade aqui, ela está vazia ou não. Ou seja, se já existe uma instância criada. Então, ela verifica. Se não existe uma instância criada, ele dá um new aqui pra gente no nosso database connection. Caso não, ele vai retornar a instância que já existe. E daí eu dou um connect. Então, o que que acontece aqui nesse nosso caso? Acontece da seguinte forma.

**[06:07]** Se eu for aqui, conexão 1, database connection, get instance, eu vou pegar uma instância de conexão com banco de dados. Se eu for agora na conexão 2 e der um get instance, eu também vou pegar uma conexão com banco de dados. Mas eu vou pegar exatamente o mesmo objeto. Então, se eu verificar aqui que a minha conexão for igual a conexão 2, você vai perceber que é true, e se eu dou um connect ele vai estar conectando de qualquer forma, por quê? Porque eu tenho o mesmo objeto apontado para as minhas duas variáveis diferentes, porque com esse get instance eu consigo garantir que eu sempre vou pegar a mesma instância que foi criada nesse método getInstance e nesse caso eu nunca vou dar um new databaseConnection para não ter a chance de eu sair criando mais instâncias desse objeto.

**[07:03]** Então é assim que o Singletool funciona, e no próximo vídeo a gente vai ver um exemplo mais prático, um pouquinho mais complexo, e ainda a gente vai ter algumas ponderações que são bem importantes. Então vamos nessa!

---

← [Conhecendo todos os padrões](../m01-fundamentos-de-design-patterns/f414-m01-a09-conhecendo-todos-os-padroes.md) · [Desenvolvendo sistema de Cache](../m02-padroes-criacionais/f414-m02-a02-desenvolvendo-sistema-de-cache.md) →
