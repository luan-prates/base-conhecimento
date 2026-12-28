---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testcontainers"
modulo: "Boas práticas e integração continua"
aula: 8
titulo: "Conclusões"
duracao: "03:42"
status: transcrita
conteudo_id: 17149
video_id: "1e4350a6-8fba-4eeb-a913-5735eb59a0dc"
temas: []
---

# Conclusões

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testcontainers](../f412-testcontainers.md) › [Boas práticas e integração continua](f412-m09-boas-praticas-e-integracao-continua.md)

← [Integração contínua](../m09-boas-praticas-e-integracao-continua/f412-m09-a07-integracao-continua.md)

## Transcrição

**[00:00]** Muito bem, chegamos ao final do nosso curso de teste containers. Eu agradeço muito a sua presença nessa jornada comigo. Espero que você tenha aprendido bastante. Eu quero aproveitar essa conclusão para deixar algumas informações finais e também algumas lições. Quanto às informações, tudo o que nós vimos durante o curso, os slides, os desenhos no Skole Draw, tudo está presente no repositório do código-fonte do curso, que está acessível para você a qualquer momento através de um link que está no histórico das aulas. Aproveite, clone esse repositório, vá além dos exemplos, tente brincar com várias coisas. Somente com a prática de fato é que você vai aprender tudo o que eu ensinei. E até mesmo se a sua stack é diferente a qualquer outra linguagem de programação suportada, pegue estes exemplos e implemente na sua stack. Isso vai ser fantástico. A partir daí eu tenho certeza que você vai conseguir construir coisas incríveis.

**[01:08]** Quanto a lições, eu quero contar uma experiência que eu tenho com empresas e com alunos normalmente conversando sobre test containers. Muitas empresas ou pessoas acabam falando assim, ah, legal, mas por que você está falando assim, ah, legal? Porque não estamos satisfeitos com a velocidade. E é justamente o que está faltando nessa questão de performance ou velocidade de execução dos testes, são fundamentos sólidos de Docker e do teste containers para saber extrair o melhor da ferramenta. Quando você vai ver, ou não se está utilizando o reuso, ou está utilizando o reuso, mas ele não é reaproveitado entre os testes ou ainda está faltando algumas configurações. Você sabe esses fundamentos.

**[02:03]** Você tem um conhecimento valioso para agregar toda a infraestrutura de testes que você tem. Porque nós conseguimos performance de fato utilizando o reuso de forma correta, como nós vimos aqui. Pegando um caso de um banco de dados, se você tem apenas um container para todos os seus testes, Isso pode ser interessante, porque você pode ter testes paralelos, rodando numa instância. Você já consegue ver se a configuração do seu banco suporta, às vezes, um monte de testes fazendo um monte de carries. Não vai ter aquele delay para ficar subindo o container. e parando ele, porque ele vai continuar ativo. Fora outras configurações que podem ser feitas, que podem ainda acelerar mais, além que nós podemos utilizar o teste containers cloud num cenário mais extremo. Então, o que falta, na verdade, são esses conhecimentos mais aprofundados e os fundamentos. Recomendação também para você poder continuar estudando Docker.

**[03:10]** porque muitas dessas configurações necessárias são configurações na imagem, configurações no container, para que você possa otimizar esses containers para os testes. No repositório do código-fonte tem o meu contato, as minhas redes sociais, se você quiser seguir, além de seguir a FullCycle também no YouTube e no Instagram. E nós vamos nos encontrando aqui na FullCycle. Um grande abraço para vocês. Até mais. Tchau!

---

← [Integração contínua](../m09-boas-praticas-e-integracao-continua/f412-m09-a07-integracao-continua.md)
