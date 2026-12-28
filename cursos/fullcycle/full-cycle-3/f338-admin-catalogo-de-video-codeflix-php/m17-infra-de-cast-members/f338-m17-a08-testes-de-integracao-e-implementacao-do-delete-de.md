---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infra de cast members"
aula: 8
titulo: "Testes de integração e implementação do delete de cast members"
duracao: "02:51"
status: transcrita
conteudo_id: 8149
video_id: "ee52aac4-7a98-4da8-86eb-72e44be93aa4"
temas: []
---

# Testes de integração e implementação do delete de cast members

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infra de cast members](f338-m17-infra-de-cast-members.md)

← [Testes de integração e implementação do update de cast members](../m17-infra-de-cast-members/f338-m17-a07-testes-de-integracao-e-implementacao-do-update-de.md) · [Criando-os-testes-do-controller-de-cast-member](../m18-api-de-cast-members/f338-m18-a01-criando-os-testes-do-controller-de-cast-member.md) →

## Transcrição

**[00:00]** Para finalizar aqui os nossos testes de implementação do repositor, nós temos agora justamente aqui fazer o nosso delete. Então vamos começar pelo teste, lembrando que o delete também tem os dois cenários, se eu passar um id inválido, ou seja, um castmember id inválido, ele tem que salvar que era certo, e é isso que a gente vai garantir primeiramente. Deixa eu copiar aqui esse exemplo daqui, por exemplo, vai lá do nosso site, porque ele está mais simples e mais fácil. a mesma regra. Temos agora o nosso teste, delete not found, onde eu vou deletar um castmember que não existe, então a gente espera uma exceção, do tipo not found except, e aqui eu vou tomar o nosso método delete. Eu também poderia simplesmente retornar um falso, mas eu acho mais interessante a gente instalar realmente uma exceção, já que eu passei um id inválido, um not found mesmo, beleza.

**[00:59]** Se eu volto obviamente não vai passar, aqui não tem que passar mesmo, e aqui já está cruzando erros porque não está passando mesmo o teste, então vou colocar essa mesma lógica daqui. Beleza, então se eu passo um id que não existe no banco, ele já vai instalar a exceção pra mim. Logo aqui, passou, maravilha. Agora, se ele existir, eu poderia até encadear aqui, o nosso delete, mas acho que assim fica mais visualmente mais didático, e eu vou realmente remover esse cara do banco, ele vai dar um return, um return true ou falso, indicando se removeu ou não.

**[01:55]** Agora aqui eu vou fazer um novo teste, onde eu vou realmente verificar se o deletou esse registro, vou criar um no banco, ou seja, pra mim tem um id válido, agora eu passo o id que realmente existe, e pra verificar se realmente removeu, nós temos aqui, o teste chamado this-asset-office-deleted, eu vou verificar se na tabela, test-members, se não existe mais o registro cuja o id bate com esse id aqui, ou seja, foi deletado a nível de só.

**[02:43]** Vamos rodar, e passou de primeira, é isso aí, e bora para as nossas próximas aulas.

---

← [Testes de integração e implementação do update de cast members](../m17-infra-de-cast-members/f338-m17-a07-testes-de-integracao-e-implementacao-do-update-de.md) · [Criando-os-testes-do-controller-de-cast-member](../m18-api-de-cast-members/f338-m18-a01-criando-os-testes-do-controller-de-cast-member.md) →
