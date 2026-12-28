---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes integração usecases categorias"
aula: 1
titulo: "Criando a estrategia para testes integrados de caso de uso"
duracao: "05:57"
status: transcrita
conteudo_id: 8472
video_id: "5df78548-93cc-40f8-bdc3-201252912d5c"
temas: []
---

# Criando a estrategia para testes integrados de caso de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes integração usecases categorias](f330-m07-testes-integracao-usecases-categorias.md)

← [Injetando a implementação do gateway nos casos de uso](../m06-infraestrutura-e-categoria/f330-m06-a17-injetando-a-implementacao-do-gateway-nos-casos-de.md) · [Testes integrados do caso de uso de criação de categoria](../m07-testes-integracao-usecases-categorias/f330-m07-a02-testes-integrados-do-caso-de-uso-de-criacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai começar o módulo 5, que é o módulo de testes integrados do caso de uso com o repositório que a gente configurou nos últimos módulos. Vamos lá! Então, na aula de hoje a gente vai começar primeiro fazendo a configuração, a casquinha que a gente vai usar para fazer os testes integrados dos casos de uso. Então, vamos aqui abrir a parte de Infrastructure, Thirsty, Testes, Java. E aqui a gente vai começar a configurar esses testes. O que eu vou fazer primeiro? Eu vou vir aqui com o comand-n e vou criar um novo pacote chamado Application. E reparem que eu tirei o Infrastructure aqui, para que ele fique assim. Infraestrutura e Aplicação. Sim, estamos dentro do módulo de Infraestrutura, mas a gente vai testar os casos de uso aqui. E os casos de uso estão dentro do pacote Application, por isso que a gente está fazendo dessa maneira. Se você for vir aqui no do Application, Thirsty, comadmimicrocatálogo, a mesma coisa, e .application. Então, como a gente vai retestar, fazer um teste integrado dos casos de uso, a gente vai deixar eles aqui. Agora, o que eu vou fazer? Eu vou mover, eu vou mover esse MySQLGate e teste, aqui para a raiz. Porque esse tipo de anotação é interessante, anotação e configuração é interessante ficar fora dos pacotes do teste. Ele é o cara da configuração do teste. Então, ele não tem muito a ver com o teste em si. Então, eu sempre gosto de deixar fora.

**[01:41]** Além disso, o que eu vou fazer? Eu vou extrair essa nossa extensão aqui, para uma classe a parte, para a gente poder reutilizá-la. Então, eu vou vir aqui, clicar aqui no pacote principal, comand-n, new javaclass, e vou colar, só que sem esse S aqui. Vai ser cleanup extension. Ele não é uma lista de extensões. Então, vou colocar aqui, e eu vou copiar tudo isso que a gente já tinha feito aqui, passar para cá. Beleza, então essa é a nossa extensão. Aí, daqui eu vou remover, porque a gente não vai mais usar essa daqui. A gente vai usar só esta nova aqui, que eu criei, que a gente extraiu para cá. Agora, o que eu vou fazer? Eu vou criar uma nova interface, que é a interface global de testes integrados. Então, eu vou copiar essa do MySQLGate aqui, usando o comand-c, vou vir aqui no pacote principal, e comand-v.

**[02:41]** Dentro dela, eu vou renomear o nome para integration-test. Beleza, agora dentro dela, o que eu vou fazer? Eu vou tirar esse component-scan e o data-jpa-test. Eles não vão ser úteis pra mim mais. Eu vou incluir o Spring Boot Test, que é uma classe mais global de testes do Spring Boot. Eu vou agora começar a configurar globalmente esse cara. E aí, a gente vai passar aqui, como classes, a gente vai passar uma classe que ele vai usar para ler ela, ler os metadados dela, entender quais configurações ele precisa habilitar o Spring Boot. E a gente vai passar a webserver-config, que é a mesma classe que a gente usa lá no nosso main. Se você vier aqui no main, é a mesma classe que a gente está usando aqui. Passando pro Spring Boot Run, a gente já abstraiu as configurações, agora a gente está passando pra configurar o ambiente de teste. E pronto, agora a gente já tem a nossa annotation de teste pra gente fazer. Eu vou criar uma classezinha sample aqui, então sample-it, de integration-test. Vou anotar, deixa eu colapsar o menu aqui, eu vou anotá-la com integration-test. E a gente vai criar aqui um public void teste. E a gente vai até injetar, por exemplo, um create use case. Vamos injetar um caso de uso, afinal é ele que a gente vai testar integrado. E vamos

**[04:25]** injetar algum outro cara aqui, um repositório, porque a gente também vai precisar usar ele, só pra gente ver se está funcionando ou não a sua configuração. Então, assert not null use case, assert not null repository, e vamos verificar. Vamos rodar esse testezinho e a gente já garante que a nossa annotation, que simplifica os testes integrados, está funcionando corretamente. Vamos lá, vamos esperar, tem mais alguma coisa aqui? Não, ok. Está pensando, está pensando, beleza. Então, ele rodou aqui o nosso teste, ele subiu todo o Spring Framework, tá vendo? Subiu todo o framework, fez a migration, sample-it, ele iniciou a classe de teste, ele até fez um find-all aqui, que faz parte do delete-all, que está lá no nosso extension. Então, é isso pessoal, a gente criou a configuração, esse módulo vai ser exclusivo para testes integrados do use case e dos repositórios. Então, dessa maneira, da forma que a gente vai fazer, a gente não vai usar mocs mais, mocs do moquito, a gente vai usar apenas mocs reais, que é persistir informação no banco, no banco em memória, e depois interagir com ela através dos use cases. Combinado? Vejo vocês na próxima aula.

---

← [Injetando a implementação do gateway nos casos de uso](../m06-infraestrutura-e-categoria/f330-m06-a17-injetando-a-implementacao-do-gateway-nos-casos-de.md) · [Testes integrados do caso de uso de criação de categoria](../m07-testes-integracao-usecases-categorias/f330-m07-a02-testes-integrados-do-caso-de-uso-de-criacao-de.md) →
