---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 21
titulo: "Testes de desserialização da classe categorylistresponse"
duracao: "02:32"
status: transcrita
conteudo_id: 8587
video_id: "a8ecc8e5-a4a3-4118-9beb-c6f86756a3c1"
temas: []
---

# Testes de desserialização da classe categorylistresponse

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Testes de serialização da classe updatecategoryrequest](../m08-api-de-categoria/f330-m08-a20-testes-de-serializacao-da-classe.md) · [Testes de desserialização da classe createcategoryrequest](../m08-api-de-categoria/f330-m08-a22-testes-de-desserializacao-da-classe.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e continuando aqui com os testes de serialização e deserialização a gente vai testar hoje o CategoryListResponse, só que a gente vai testar apenas o Marshall, que é converter ele para o JSON final. Então vamos lá no modelzinho, vamos copiar aqui o nomezinho dele, vamos aqui no modo de baixo agora, eu queria ensinar para vocês uma parada, eu sempre faço dessa forma para ser sincero, mas também dá para usar o próprio IntelliJ, create a test aqui embaixo, no meu é option return, então converte record to class, interessante, ele já converte bonitão aqui para a gente, bom saber disso, mas na verdade é option enter, create test, e aí ele já vai criar aqui o teste no mesmo caminho que a gente está criando aqui, já está trazendo os assertions de tudo aqui, muito bacana.

**[01:01]** Então, JacksonTester, vamos trazer o JacksonTester aqui agora, eu tenho copiado aqui, então CategoryResponse, JSON, show de bola, auto-hide, esse cara, como é só serialização, converter para string, para o JSON, eu vou criar apenas o TestMarshall, teste e ele é void. Beleza, como esse cara é muito parecido com o do response, eu vou vir aqui, não sou burro nem nada, e vou copiar esse cara aqui bonito, deixa eu colapsar para ficar mais fácil de enxergar, e o nosso ListResponse, ele não tem o UpdatedAt aqui, então ele não precisa aqui do UpdatedAt, não precisa do UpdatedAt, e aí a gente põe a exception lá e vamos executar o teste.

**[02:14]** Eu sempre deixo a exception genérica, mas se quiser deixar o Iout também não tem problema. E o testezinho passou, o teste de Marshall também está funcionando, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes de serialização da classe updatecategoryrequest](../m08-api-de-categoria/f330-m08-a20-testes-de-serializacao-da-classe.md) · [Testes de desserialização da classe createcategoryrequest](../m08-api-de-categoria/f330-m08-a22-testes-de-desserializacao-da-classe.md) →
