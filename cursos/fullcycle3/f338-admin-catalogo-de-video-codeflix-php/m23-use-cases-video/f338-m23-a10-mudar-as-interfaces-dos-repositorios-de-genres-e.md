---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases vídeo"
aula: 10
titulo: "Mudar as interfaces dos repositórios de genres e castmenbers"
duracao: "04:39"
status: transcrita
conteudo_id: 8539
video_id: "9de425fe-e922-46e8-ac85-d6afc76c0f3c"
temas: []
---

# Mudar as interfaces dos repositórios de genres e castmenbers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases vídeo](f338-m23-use-cases-video.md)

← [Corrigir mocks das interfaces](../m23-use-cases-video/f338-m23-a09-corrigir-mocks-das-interfaces.md) · [Injetar as interfaces dos repositórios no caso de uso de criação de video](../m23-use-cases-video/f338-m23-a11-injetar-as-interfaces-dos-repositorios-no-caso-de.md) →

## Transcrição

**[00:00]** Agora a gente vai precisar injetar mais duas interfaces aqui no nosso CreateVideo porque o que acontece, quando a gente vai colocar aqui ó exatamente como a gente fez lá no nosso ModedGenerals esses IDs das categorias no vídeo a gente recebe esses IDs de onde a entrada logo é a entrada do usuário e o que acontece? se por acaso o usuário passa um ID inválido então aqui a gente tem que ser capaz de validar isso pra categoria já tem tudo isso pronto ou seja, se eu olhar aqui no nosso de categoria deixa eu abrir o repositório categoria, categoria, repositório, interface veja que ele já tem esse método aqui ó GetIDsListIDs retorna justamente, ou seja, eu passo o ID de lista que é justamente o que a gente recebeu lá por exemplo o ID 1, 2, 3 logo é um ID só pra gente entender de nada mas esses IDs não existem no banco então logo ele vai retornar apenas os IDs que existem apenas o 1 e o 3 por exemplo, o 2 não existe então veja que foi incoerente então a gente recebeu um ID que está inválido então eu não posso passar esse ID inválido pra minha entidade, porque se eu passo eu vou ter uma entidade de ano estado errado e isso aí fere muito os princípios do DDD então o que a gente tem que fazer?

**[01:06]** essa mesma dinâmica que a gente fez aqui pra categoria eu tenho que fazer ela pra general porque eu preciso também passar o ID os IDs que eu vou receber pro general e eu retorno os IDs que realmente existem no banco pra gente conseguir fazer essa mesma validação então eu vou copiar aqui, esse método depois de uma proposta de refatoração que eu faço aqui do NUMAIS das entidades também, vai ser interessante exatamente como a gente fez no vídeo, ficou muito mais legal então eu copiei aqui vem aqui no nosso general vou colocar esse método aqui em qualquer lugar onde que eu coloquei? só pra seguir a mesma linha? beleza getIDs, listIDs e aqui eu vou receber um array de generals perfeito? isso aqui já vai falhar no repositório de general, tem que falhar mesmo e também que a gente precisa do nosso CASTMEMBER eu vou fazer a mesma coisa CASTMEMBER aí diz, perfeito os nossos dois repositórios já vai dando erro já vai dar um teste que vai quebrar tudo essa é uma vantagem de teste, isso que ele garante que está tudo certinho então vamos aqui para o nosso repositório vamos aqui no nosso general veja que já está dando erro e agora vamos implementar neste cara daqui, exatamente como a gente fez no vídeo de categoria, posso copiar vou copiar este método aqui categoria

**[02:46]** agora eu vou lá no nosso general e implemento este método aqui eu estou recebendo vou copiar até a anotação GeneralsIDs perfeito eu simplesmente recupero todas as categorias que dei no banco, ou seja, através do IDFCB faço um plug para pegar apenas o ID e retorno um array, que é o que a gente espera ali só isso e nada mais aqui já parou de dar erro vou brincar no meu de CASTMEMBER repositório de CASTMEMBER também veja que está dando erro e agora implemento o nosso método CASTIDs BYDIDs CASTMEMBERs IDs perfeito então as interfaces estão prontas, os repositórios foram corrigidos também e a partir de agora a gente consegue fazer estes testes aí se você quiser também fazer um teste de reintegração lá no repositório para ver se realmente vai retornar os IDs corretos, pode fazer, mas como a gente já fez a descoberta na categoria, ok, mas o interessante também é que você faça, eu até deixo como desafio que você faça exatamente aqueles mesmos testes que a gente fez lá na parte de categoria, que é justamente retornar os IDs das categorias você vai ver que vai funcionar tudo tranquilo algo bem fácil de fazer e a gente precisava disso, porque a partir de agora o próximo passo que a gente vai fazer na próxima aula é justamente definir aqui a assinatura deste nosso novo método ou seja, o nosso use case de criação de vídeo, agora eu vou precisar injetar a interface de categoria, que eu vou precisar recuperar as categorias para o ID, eu vou precisar injetar também a interface de genre, que eu vou precisar recuperar os gêneros para o ID

**[04:26]** para validar, para você ter uma entidade realmente válida, entidade de vídeo válida a partir destes dados e também o CASTMEMBER, então eu vou injetar mais três interfaces aqui neste cara talvez esteja ficando bem complexo

---

← [Corrigir mocks das interfaces](../m23-use-cases-video/f338-m23-a09-corrigir-mocks-das-interfaces.md) · [Injetar as interfaces dos repositórios no caso de uso de criação de video](../m23-use-cases-video/f338-m23-a11-injetar-as-interfaces-dos-repositorios-no-caso-de.md) →
