---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 7
titulo: "Implementando o método create do gateway de categoria"
duracao: "01:56"
status: transcrita
conteudo_id: 8422
video_id: "9a4a7653-52b2-4edb-a90e-d1c49ee2aab6"
temas: []
---

# Implementando o método create do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Testes integrados do método create do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a06-testes-integrados-do-metodo-create-do-gateway-de.md) · [Testes integrados do category repository para cenários not nullable](../m06-infraestrutura-e-categoria/f330-m06-a08-testes-integrados-do-category-repository-para.md) →

## Transcrição

**[00:00]** Bom, dando continuidade aqui, a gente rodou o teste e obviamente ele quebrou, porque a gente não persistiu nenhuma informação, e aí agora a gente vai começar a persistir, então vamos implementar de fato aqui o nosso MySQL Gated categoria. Então o método create, colocar um finalzinho aqui, ele está recebendo uma categoria, ele tem que persistir e retornar uma categoria. Bom, é basicamente chamar o nosso repository, diz repository.saveAcategory, e na verdade a gente tem que converter para um JPA Entity e retornar um ToAggregate.

**[00:48]** Então basicamente a gente gera um JPA Entity a partir do nosso agregado, manda salvar e o que retornar a gente converte para ToAggregate. Vamos executar aqui o nosso teste, vamos até aqui ver, então agora esse cara deveria passar e passou como esperado, então a gente está gerando uma instância da nova categoria, a gente acerta que não tem nada no banco antes de chamar o Gated, a gente chama o Gated, na volta a gente acerta que tem uma informação no banco e não tem duas nem três, então tem uma informação no banco, a gente faz um assert do que retornou do Gated e faz um assert do que de fato está persistido, para garantir que não tem nenhum valor, para garantir que nenhuma lógica do nosso Gated está fazendo algum set ou get errôneo, então basicamente é isso, é bastante simples o nosso método create, e agora vamos para os próximos, mas eu vejo você na próxima aula.

---

← [Testes integrados do método create do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a06-testes-integrados-do-metodo-create-do-gateway-de.md) · [Testes integrados do category repository para cenários not nullable](../m06-infraestrutura-e-categoria/f330-m06-a08-testes-integrados-do-category-repository-para.md) →
