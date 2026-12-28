---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testcontainers"
modulo: "Boas práticas e integração continua"
aula: 2
titulo: "Guia de boas práticas do Testcontainers"
duracao: "04:05"
status: transcrita
conteudo_id: 17143
video_id: "31127b56-711d-41ba-bdf4-41cf7d8ea60c"
temas: []
---

# Guia de boas práticas do Testcontainers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testcontainers](../f412-testcontainers.md) › [Boas práticas e integração continua](f412-m09-boas-praticas-e-integracao-continua.md)

← [Boas práticas e integração contínua](../m09-boas-praticas-e-integracao-continua/f412-m09-a01-boas-praticas-e-integracao-continua.md) · [Debugging and troubleshooting](../m09-boas-praticas-e-integracao-continua/f412-m09-a03-debugging-and-troubleshooting.md) →

## Transcrição

**[00:01]** Nesta aula, eu quero mostrar para você um guia que eu fiz com material riquíssimo sobre boas práticas para usar teste containers. Eu fiz um Markdown com mais de 1500 linhas, com muitos exemplos. Acho que tem mais de 1500 linhas. Chegando aqui no final, 1511. Você pode ver com calma, vai estar no código fonte na pasta 18 best practices. Ele também é um compilado, um resumo de muitas coisas que nós vimos durante o curso, como evitar usar portas fixas, evitar usar hostname fixo, copiar arquivos ao invés de montar volumes, porque se você tiver um docker remoto não vai funcionar. Às vezes você não... Ah, nunca vou ter um docker remoto na minha máquina. Mas no ambiente de integração contínua você vai ter.

**[01:00]** E nós queremos que os testes rodem em qualquer lugar. Tem um outro material, que é um dos mais importantes aqui, que é sobre como você organizar os seus Docker Composes, porque isso é muito comum. Você vai acabar tendo um Docker Compose para Dev, então a recomendação seria criar outro para o teste. que aí você consolida todos os seus containers, é semelhante ao que nós vimos lá no capítulo de Docker Compose, mas nós podemos estar desenvolvendo dentro de um container. Então, nós queremos rodar também os testes dentro de um container. Podemos usar aquela abordagem que nós aprendemos no Docker Adult, Docker Outside of Docker. Então, criamos um container nesse arquivo juntamente com os outros, mas colocando profiles, pode ser um profile geral, para que num DevContainer, ou quando você roda de um Docker Compose Up, ele só suba exatamente aquele container para que você possa começar a rodar os seus testes. E aí, para subir os outros, você tem esse profile. Então, existe essa segmentação. Ou, se for mais complexo ainda, você pode criar aquela variação de profiles que nós já aprendemos também. Então, o seu container continua sem o profile, aquele container que você sobe para rodar os testes, enfim. Então tem um material riquíssimo para você poder extrair o melhor do teste de containers. Olhe com calma, vá consultando, vá implementando isso à medida que seja necessário. Quero também falar sobre Java porque tem uma parte aqui que se chama integração.

**[02:43]** Apesar que não foi uma boa pesquisa, quero olhar o código fonte que vai ficar mais fácil. Ou melhor, Spring. Como o TestContainer foi criado inicialmente para Java, ele tem uma integração diferenciada para o Spring. Eu curto bastante as annotations que você coloca em cima dos testes, e aí ele já faz o controle do ciclo de vida. Na verdade, chega a ser mais simples ainda que o JavaScript, mas tem integração com o Quarkus, com o Micronaut. Então, fique ligado nisso, porque à medida que passar o tempo, mais e mais integrações podem estar presentes na sua stack ou no seu framework, facilitando mais ainda o uso do teste containers. Temos também padrões para ser usado em testes. Você pode usar factories, builders, hooks. Isso vale também para a montagem dos próprios containers. Usar o padrão factory para criar os containers é interessante porque você consegue fazer um reúso melhor ou usar helpers também pode ser uma opção se for interessante para sua linguagem então aproveitem esse material para que você possa extrair o que há de melhor e usar com maestria essa ferramenta

---

← [Boas práticas e integração contínua](../m09-boas-praticas-e-integracao-continua/f412-m09-a01-boas-praticas-e-integracao-continua.md) · [Debugging and troubleshooting](../m09-boas-praticas-e-integracao-continua/f412-m09-a03-debugging-and-troubleshooting.md) →
