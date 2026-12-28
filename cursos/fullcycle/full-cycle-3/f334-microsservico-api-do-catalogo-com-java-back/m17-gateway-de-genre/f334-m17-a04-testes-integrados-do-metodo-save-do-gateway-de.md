---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de genre"
aula: 4
titulo: "Testes integrados do método save do gateway de genre"
duracao: "03:52"
status: transcrita
conteudo_id: 12639
video_id: "961cea31-1865-446c-a2e8-28ce12beb9bb"
temas: []
---

# Testes integrados do método save do gateway de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de genre](f334-m17-gateway-de-genre.md)

← [Criando a implementação do gateway de genre](../m17-gateway-de-genre/f334-m17-a03-criando-a-implementacao-do-gateway-de-genre.md) · [implementando o método save do gateway de genre](../m17-gateway-de-genre/f334-m17-a05-implementando-o-metodo-save-do-gateway-de-genre.md) →

## Transcrição

**[00:00]** Bom, o primeiro método que a gente vai implementar é o save, né? E vamos começar pelos testes, depois a gente implementa ele. Então eu vou usar aqui da IDE para criar uma classe de teste. Então ela já criou aqui. E eu vou pegar os testes do cast member e vou trazer para cá então. Então eles têm esse abstract elasticsearch gateway, a gente vai precisar do gateway e do repository e eu vou trazer os testes de save que no caso tem um testezinho só. Beleza. Vamos trazer aqui então o private genre elasticsearch gateway vou trazer só chamá-lo de GenreGateway e vamos trazer o GenreRepository AutoLighted e aqui AutoLighted esse cara aqui, esse aqui show de bola é então a guia da igreja quando o conselho persiste então vamos instanciar aqui o janela tech o fenômeno para tech é janeiro gay que o output deveria ser igual ao Tag.

**[01:26]** E vamos trazer aqui o Genre Repository, FindById. E renomear ActualGenre. E aí vamos verificar aqui Categories, é a mesma coisa que o Categories de lá. O DeleteJet é o mesmo que o deleteJet que foi e o active também é o mesmo que o active que foi só que esse nosso aqui ele tá ativo o true e também tem data de deleção, interessante né vamos cambiar pra false só pra... vamos deixar o outro um falso então o tec tru e nulo o business falso beleza está testando vamos estar o que daí ele já persiste tudo show de bola vamos executar o nosso testezinho eu gosto de sempre primeira vez rodar com o debug para verificar tudo o que está acontecendo com certeza o teste vai falhar porque a gente ainda não fez a implementação então vamos vamos fazer o seguinte, vou cancelar ele aqui e vou fazer diferente uma parada aqui.

**[02:48]** Isso aqui eu vou fazer diferente. Ao invés de givenValidActiveGenreWhenCalledSaveShouldPersist. Então esse é ativo e aí eu vou fazer um testezinho aqui given inactive general, ou seja pause e deleteJet uma data e esse aqui virou tec esse aqui tambémou tec esse aqui também é tec fechou, então assim a gente está testando os dois mundos de maneira bem explícita e não implícita se alguém fosse lá no cara e mudasse para true ou mudasse para false ia refletir nesse teste sem a pessoa saber que não é algo muito interessante então, beleza, temos os dois testezinhos aqui na próxima a gente é a gente implementa o save

---

← [Criando a implementação do gateway de genre](../m17-gateway-de-genre/f334-m17-a03-criando-a-implementacao-do-gateway-de-genre.md) · [implementando o método save do gateway de genre](../m17-gateway-de-genre/f334-m17-a05-implementando-o-metodo-save-do-gateway-de-genre.md) →
