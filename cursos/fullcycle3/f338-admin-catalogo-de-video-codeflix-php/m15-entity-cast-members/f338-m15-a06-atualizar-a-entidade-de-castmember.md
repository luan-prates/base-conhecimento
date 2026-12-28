---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entity cast members"
aula: 6
titulo: "Atualizar a entidade de castmember"
duracao: "03:06"
status: transcrita
conteudo_id: 8061
video_id: "0ecb21ae-e731-49a8-9105-d46e2145fa76"
temas: []
---

# Atualizar a entidade de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entity cast members](f338-m15-entity-cast-members.md)

← [Validação da entidade de castmember](../m15-entity-cast-members/f338-m15-a05-validacao-da-entidade-de-castmember.md) · [Criar a interface do repositório do agregado de castmember](../m15-entity-cast-members/f338-m15-a07-criar-a-interface-do-repositorio-do-agregado-de.md) →

## Transcrição

**[00:00]** Faltou uma coisinha só para a gente finalizar aqui o nosso Cast Member, que é justamente o Update. Normalmente eu esqueço isso. Então, vou salvar esse commit. Então agora vamos fazer o nosso Update. Então vamos testar aqui o Update. Vou testar também o iCept onde é o Update. Vou chamar de TestCeptionUpdate. Então se eu tento criar uma entidade com o nome válido, ele já vai falhar para mim. Então nem vou chegar no Update. Aqui eu nem vou conseguir, vou fazer isso aqui, onde eu vou passar o newName.

**[00:59]** Depois a gente simplesmente verificaria fazendo isso, assertEquals para verificar se realmente mudou. AssertEquals. O nome esperado é newName. E se eu pegaria o name? Isso que obviamente vai falhar. Inclusive vai falhar duas vezes, vai ter um erro de implementação nisso, porque a gente não deu um Update. E já criou o nosso Update. Aqui o nosso método Update. Aqui eu já obriguei e falei que o nome do parâmetro é newName. Muito bom. String name.

**[01:52]** E como a gente não vai ter return, a gente pode colocar um return void. Return never. E aqui a gente pega o name, que eu já tenho. E recebe o name que eu tenho como parâmetro. E novamente a gente faz a validação. Essa validação é bem importante. Para garantir que quando eu estou atualizando o nome aqui, eu passei o nome realmente válido. Tendo ali essa quantidade de caracteres, etc. Se eu rodo aqui, tem que dar certo, porque a gente fez o nosso primeiro Update. Vou pegar esse aqui agora. Duplico isso. Agora eu vou passar dados válidos. Então a gente não vai esperar não a sessão. Vou usar um teste Update. Um teste Update.

**[02:40]** Name, agora eu vou colocar um correctName. Name. E quando eu atualizar, vai estar o newName. Eu posso até fazer uma sessão também antes e depois, para verificar. Então antes, o name era simplesmente name. E depois que eu atualizo, o name é newName. Perfeito. Rodo aqui e... Passou. Bora!

---

← [Validação da entidade de castmember](../m15-entity-cast-members/f338-m15-a05-validacao-da-entidade-de-castmember.md) · [Criar a interface do repositório do agregado de castmember](../m15-entity-cast-members/f338-m15-a07-criar-a-interface-do-repositorio-do-agregado-de.md) →
