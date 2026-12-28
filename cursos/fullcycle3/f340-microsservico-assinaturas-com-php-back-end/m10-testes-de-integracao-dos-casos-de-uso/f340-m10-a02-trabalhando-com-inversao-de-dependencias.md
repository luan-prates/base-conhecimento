---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 2
titulo: "Trabalhando com inversão de dependências"
duracao: "03:17"
status: transcrita
conteudo_id: 13259
video_id: "2716093e-e871-424d-b442-a4453db595e5"
temas: []
---

# Trabalhando com inversão de dependências

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Testando o caso de uso de criar um novo plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a01-testando-o-caso-de-uso-de-criar-um-novo-plano.md) · [Testando a criação do plano no banco de dados](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a03-testando-a-criacao-do-plano-no-banco-de-dados.md) →

## Transcrição

**[00:00]** Então, continuando aqui, o que a gente vai fazer agora? Justamente o Bind, ou seja, quando eu injetar uma interface, ele vai automaticamente, ou automagicamente, ele vai injetar aqui e trocar por uma classe concreta. A gente já tem a classe concreta do repositório. Então vamos fazer essa brincadeira agora. Para isso, eu posso utilizar um Provider que já existe para fazer esse Bind, ou eu posso criar um Provider só para fazer essas ações. Particularmente a gente prefere a segunda opção, criar um Provider só para isso. Vamos criar aqui um novo Provider, PHP Arts Make 2.0 Provider, vou chamar esse cara aqui de RepositorServesProvider, e nele, aqui no nosso método register, a gente faz esse Bind. Então eu posso criar um Dis, Singleton, aí nós temos aqui DisApp, Singleton, aí eu posso fazer o Bind ou Singleton, o Singleton cria uma única instância, então, por esse caso aqui faz sentido. A gente passa a nossa classe concreta, a nossa classe abstrata, que é a nossa interface. Qual que é a nossa interface? Que é o nosso ClamRepositorInterface. Eu vou falar assim, quando utilizar esse cara, na realidade, não utiliza ele, mas utiliza essa classe aqui, que é o nosso ClamRepositor.

**[01:23]** É justamente aquele plano que a gente implementou no nosso último módulo. Então, basicamente é isso. Para tudo que a gente for trabalhar com inversão de dependência, a gente joga para cá. Então, se a gente, por exemplo, precisar trocar esse ClamRepositor, que hoje implementa o cliente, por uma outra classe que implementa o Doctrine. Simples, eu vou lá, implemento a nova classe, para utilizar o Doctrine, e venho aqui no nosso Bind, do nosso ApostarSalesProvider, e simplesmente faço a mudança da classe. Então, vejamos se não muda lugar nenhum mais. Apenas faço a nova implementação e mudo o nosso Bind. Eu tenho que declarar esse Provider aqui, algo bem importante. Click Config, App, aqui embaixo a gente tem todos os nossos Providers. Vamos ver aqui porque mudou. No caso, os Providers agora, porque o Larvo, na versão 11, mudou muita coisa. Especialmente na função de Provider, Autoload, Bootstrap. Aqui em Providers, veja que ele já declarou aqui para mim, bonitinho.

**[02:25]** Ele declara aqui em Providers e já inclui ele. Então, perfeito, já está declarado esse meu novo Provider. Pronto. O App aqui, porque nas versões anteriores do Larvo, ele estava ali dentro. Mas, enfim, deu certo. Agora vou rodar o meu teste aqui de novo e vamos ver se a nossa brincadeira funciona. Vou rodar os testes aqui, vamos ver se vai dar certo. Olha só que já deu certo. Então, ele já entende. Onde eu estiver instanciando essa interface, ou injetando essa interface, estou tranquilo em relação a isso. Então, onde eu estiver injetando ela, aqui de todo jeito eu preciso passar essa interface, porque ele espera ela aqui. Mas, o resumo é que a gente sempre vai trabalhar com a interface, não com a classe concreta. Mudando a classe concreta, tudo continua funcionando da mesma forma. Então, por ora que a gente precisa é isso. E, bora continuar.

---

← [Testando o caso de uso de criar um novo plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a01-testando-o-caso-de-uso-de-criar-um-novo-plano.md) · [Testando a criação do plano no banco de dados](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a03-testando-a-criacao-do-plano-no-banco-de-dados.md) →
