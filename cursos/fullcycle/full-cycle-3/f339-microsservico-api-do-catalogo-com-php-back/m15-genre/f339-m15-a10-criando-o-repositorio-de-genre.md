---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 10
titulo: "Criando o repositório de genre"
duracao: "06:45"
status: transcrita
conteudo_id: 11426
video_id: "19024122-a825-459c-b3ca-2ca88d75db5f"
temas: []
---

# Criando o repositório de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Criando o unit test do repositório de genre](../m15-genre/f339-m15-a09-criando-o-unit-test-do-repositorio-de-genre.md) · [Refatorar o namespace da interface do elasticsearch](../m15-genre/f339-m15-a11-refatorar-o-namespace-da-interface-do.md) →

## Transcrição

**[00:00]** Continuando então, agora a gente vai fazer a implementação real, agora a gente já tem um teste, o teste está falhando obviamente porque não tem esse general repositor, então nós vamos criar esse cara e vamos trabalhar nele. Então o core dele é esse daqui, ou seja, onde ele vai ficar localizado e vamos criar essa classezinha então. Então aqui dentro de core, first core, nós temos o general, a gente vai criar um arquivo dentro de infra e dentro de infra nós temos o nosso general repositor.php. Beleza, aí a gente pode pegar esse cara aqui como base também já do categor repositor, lembrando que a gente vai pensar em estratégias para reaproveitar isso daqui, é bem importante essa técnica de reaproveitamento, ele está fazendo esse copia e cola toda hora, e a gente pode enxugar código cache interessante, especialmente porque é bem padronizar nossos dados aqui.

**[00:56]** Enfim, vamos ver aqui a nossa técnica padrão, o categor eu passo para general, o categor eu passo para general, mas não tem nada, vamos ver aqui, o categor eu passo para general, perfeito, vou cortar aqui essa interface, está dando erro, elasticsearch, elastic client interface, client interface, não estou encontrando esse cara nesse path daqui, por que eu vejo isso?

**[01:42]** Vamos trabalhar aqui então, agora é importante a gente dar uma conferida já que a gente aproveitou o código, então é importante conferir se está tudo certo, basicamente está certo, estou especificando o tipo de retorno, retorno a rede general, beleza, certo, e aqui o que eu queria, unir o general, estava passando a description que eu não preciso, perfeito, é isso, agora é entender por que esse elastic client interface está errado, importei de novo, agora sim, o que tinha de errado, vou cortar aqui de novo, porque ele ficou dentro do categor, esse contrato aqui é uma refutação importante, ele não é específico só de categoria, ele é dos outros módulos também, foi algo que acabou passando batido, então o que a gente vai fazer, tem que mover esse cara aqui para algo que eu possa aproveitar, então a gente já tem essa estrutura, então o que eu vou fazer aqui, agora, por enquanto, eu vou deixar assim, porque vai ter que dar um refactor para mudar o namespace desse cara, e a chance que ele abra outras partes é importante, por isso que eu tenho que rodar os testes também, então por ora, eu vou deixar assim, vou utilizar ele no lugar errado, beleza, agora eu volto para cá e vamos ver o que está errado, esse mock elastic, está dando esse warning, está funcionando,

**[03:34]** mas, a questão aqui do nosso interface, aqui é a mesma coisa, mock, faz um dis, perfeito, vou rodar todos os testes desse arquivo, teve alguns erros aqui, e vamos entender o porquê, vamos ver qual o erro, quais erros não passaram, todos passaram, apenas aqui, nem um passou, vamos entender o porquê, vou ler a mensagem de erro primeiramente, é importante a gente ler, está dando um erro aqui, agora faltou algo importante, porque quando a gente injetou aquela interface no repositório, faltou, obviamente, a gente fazer o bind, porque aqui o nosso projeto não tem conhecimento de quem é esse cara, agora como a gente tem implementação real, ou seja, a gente tem um repositório aqui, eu preciso ir lá no Laravel, ou seja, lá no nosso App Service Provider, e aqui a gente faz esse bind, como posso ver aqui, copio daqui, bota para baixo, e aqui eu vou falar assim, onde injetar?

**[05:09]** generaRepositórioInterface, importar esse cara, se importar certinho, vou dar um CTRL Z nesse import, vou fazer assim, é cada languagem diferente, então dá na mesma, gera o repositório interface, injeta o generaRepositório, aqui, se importou certinho, importou, tudo bonitinho, legal, se a gente tiver muitos binds, a gente pode até criar um Service Provider, seja um Provider específico só para fazer esses binds, bem fácil fazer isso no Laravel, beleza, maravilha, então agora se eu rodar aqui o teste, provavelmente já mudou, se tiver erro é outro erro agora, olha, agora tem outro erro, está dando o mesmo erro ainda, então aqui é o nosso generaRepositório, o nosso construtor, ele espera algo do LST interface, mas recebeu mock, vou ver se importei aqui também certinho o nosso teste, LST Client Interface, aqui está a genera, até agora, roda aqui de novo, já passou, então a nossa implementação e o teste passou, agora depois, na próxima aula, para não ficar confusa, a gente vai fazer aqui o Refractor, onde eu tenho que mover esse contrato aqui, essa nossa interface, de forma que ela fica comum para todos os repositórios, então é isso que a gente vai fazer na próxima aula, fazer um Refractor bem importante, e é isso aí, e bora continuar.

---

← [Criando o unit test do repositório de genre](../m15-genre/f339-m15-a09-criando-o-unit-test-do-repositorio-de-genre.md) · [Refatorar o namespace da interface do elasticsearch](../m15-genre/f339-m15-a11-refatorar-o-namespace-da-interface-do.md) →
