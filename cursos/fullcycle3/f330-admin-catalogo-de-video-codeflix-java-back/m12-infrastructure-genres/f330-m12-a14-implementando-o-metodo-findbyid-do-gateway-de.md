---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 14
titulo: "Implementando o método findbyid do gateway de genre"
duracao: "01:42"
status: transcrita
conteudo_id: 8801
video_id: "f8f29823-f4f8-4dad-b2b4-84dfe30a0b14"
temas: []
---

# Implementando o método findbyid do gateway de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Testes integrados do método findbyid do gateway de genre](../m12-infrastructure-genres/f330-m12-a13-testes-integrados-do-metodo-findbyid-do-gateway.md) · [Testes integrados do método findall do gateway de genre](../m12-infrastructure-genres/f330-m12-a15-testes-integrados-do-metodo-findall-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e na aula de hoje a gente vai implementar o método findByIG de fato, né, que na aula anterior a gente fez só o teste integrado. Então, vamos lá, vamos abrir aqui o nosso generalMySQLGateway e ele tá vazio aqui, ué ué, carinha de triste. Então vamos colocar aqui como final, vamos ver se tudo tá como final aqui já. Final até, vamos pôr um final nesse aqui também. Beleza, então o que a gente vai fazer aqui, né? Diz generalRepository.findByID e aí mapToAggregate, né, então se tiver um valor ele vai cair nessa função map, ele vai chamar o ToAggregate, se não tiver ele retorna um empty, né, então vamos lá até o nosso MySQLTest, vamos executar todos os nossos testes e ver se tá tudo passando corretamente como esperado.

**[00:57]** Legal, opa, um cara falhou aqui, vamos ver o que aconteceu. Ah tá, claro, a verificação do toSorted, né, que a gente tem que sempre expectedCategoriesToSorted e sorted aqui também, vamos executar novamente. Bonito e bacana, né, então agora sim tá retornando tudo bonitinho. Espero que vocês tenham gostado, na próxima aula a gente já vai pro último método, né, o findAll e já estamos encerrando esse nosso módulo e vejo vocês na próxima aula.

---

← [Testes integrados do método findbyid do gateway de genre](../m12-infrastructure-genres/f330-m12-a13-testes-integrados-do-metodo-findbyid-do-gateway.md) · [Testes integrados do método findall do gateway de genre](../m12-infrastructure-genres/f330-m12-a15-testes-integrados-do-metodo-findall-do-gateway-de.md) →
