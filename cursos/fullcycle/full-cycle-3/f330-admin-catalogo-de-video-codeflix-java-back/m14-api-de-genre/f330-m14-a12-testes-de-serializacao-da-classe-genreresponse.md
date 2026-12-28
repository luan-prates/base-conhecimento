---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de Genre"
aula: 12
titulo: "Testes de serialização da classe genreresponse"
duracao: "02:36"
status: transcrita
conteudo_id: 8876
video_id: "d46e0b20-42f0-4a13-9f31-3e6b4a304157"
temas: []
---

# Testes de serialização da classe genreresponse

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de Genre](f330-m14-api-de-genre.md)

← [Implementando o endpoint de listagem de gênero](../m14-api-de-genre/f330-m14-a11-implementando-o-endpoint-de-listagem-de-genero.md) · [Testes de serialização da classe updategenrerequest](../m14-api-de-genre/f330-m14-a13-testes-de-serializacao-da-classe.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar os testes de Marshall e Unmarshall das nossas models que a gente utilizou nas controllers. Então, vamos lá. Vamos abrir a parte de teste aqui. Vamos abrir infraestrutura. A gente tem gênero e categoria. Na categoria a gente tem aqui o packaging, o model e todos os testes. Então a gente vai fazer com o mesmo padrão. Vamos criar aqui um model dentro de gênero, de genre. E agora a gente vai fazer um por um. Vamos começar com, por exemplo, o response, o simples response. Então, genre response test. Eu vou copiar e colar mesmo, porque daí a gente só atualiza as referências. Então, genre response. Ele vai ser aqui o genre response. Tem o Unmarshall também. Beleza. Então, o que a gente espera? Genre response.

**[01:00]** Então, ele vai name. Vou mudar aqui pra ação, pra ficar coerente. Ele não tem descrição, então é o categories. E aí aqui a gente vai criar um list of 1, 2, 3. Que é o ID das categorias. Então, vamos passar ele aqui. Aqui vai ser categories ID. Expected categories. Beleza. Aqui também a mesma coisa. Categories ID. E aí a gente vai passar aqui. Esse vai ser expected. Category no singular, porque a gente vai ser um só.

**[01:50]** Apenas. Então, vamos pôr aqui 4, 5, 6. Vamos dar um nome pra ação. Beleza. E aí aqui é category e a list desse cara aqui. Beleza. Vamos mudar o nosso teste pra ver se tá passando. Excelente. Então, os dois testes passaram. Tanto fazendo unmarshall, que é converter do JSON pro objeto, quanto pro marshall, que é converter do objeto para algo transferível na rede, que no caso é um JSON. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Implementando o endpoint de listagem de gênero](../m14-api-de-genre/f330-m14-a11-implementando-o-endpoint-de-listagem-de-genero.md) · [Testes de serialização da classe updategenrerequest](../m14-api-de-genre/f330-m14-a13-testes-de-serializacao-da-classe.md) →
