---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase de gêneros"
aula: 12
titulo: "Testar e implementar o usecase de deletar genre parte 2"
duracao: "07:24"
status: transcrita
conteudo_id: 7948
video_id: "4765c4c2-146f-4330-b5d7-f9bd7339b5c7"
temas: []
---

# Testar e implementar o usecase de deletar genre parte 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase de gêneros](f338-m11-usecase-de-generos.md)

← [Testar e implementar o usecase de deletar genre](../m11-usecase-de-generos/f338-m11-a11-testar-e-implementar-o-usecase-de-deletar-genre.md) · [Spies nos testes de unidade de genre](../m11-usecase-de-generos/f338-m11-a13-spies-nos-testes-de-unidade-de-genre.md) →

## Transcrição

**[00:00]** Então agora vamos continuar aqui no nosso delete de unused case. O próximo passo que eu vou determinar aqui pelo teste, é falar que ele precisa ter um método execute. Nesse método execute, veja que eu não tenho esse método execute, posso selecionar e implementar ele. Nesse execute, pelo teste, eu vou obrigar a implementar, injetar aqui um DTO de entrada, que é justamente esse DTO que nem existe ainda. Tá nesse namespace, que é o delete de output de DTO. Então eu tenho que mocar esse cara. Na verdade é o de output não, eu tenho que pegar aqui o nosso de input.

**[00:49]** E esse não existe. Deixa eu mocar ele aqui. Moque, input, DTO, recebe. Moque, moque, pega o nosso de input DTO. E de parâmetro a gente passa o id, ou seja, o id do general que eu quero deletar. Que é esse id que inteira o fake aqui. Não precisa ter mais nada além disso, que ele vai receber apenas o id. E aqui a gente passa o nosso moque de input. Então agora é a nossa implementação, e aqui a gente recebe o nosso general, input e DTO.

**[01:46]** Tá certinho, vou só rodar o teste que tem que passar, vamos manter ele. Perfeito. Vou determinar o response. Response. Então, disassert, response off. Então o que é esperado? Esperado que seja o nosso delete general, output DTO. Que é este cara daqui. Que ainda nem existe. Seu roda agora não tem que passar, tem que dar erro. Deu um erro, porque esse cara não existe, perfeito.

**[02:33]** Então agora é que eu tenho que vir falar com o retorno deste método. É o nosso delete general, output DTO. Ainda não tem erro. E vamos implementar este nosso DTO de delete. Também dentro de user case, DTOs, general, cria aqui o nosso diretório. Delete, e aqui dentro eu crio o nosso arquivo, general, output DTO. O que o nosso delete precisa ter? Exatamente como a gente tem aqui no D categoria. Bem simples. Vai ter que ter um public success, para encher a carteira com sucesso ou não. Unindo a especificação dos nomes de delete.

**[03:23]** Perfeito. Outro aqui ainda está dando erro. Delete general. Delete general, não general delete. Delete general output DTO. Aqui. Só para fazer passar pelo teste. Fazer aqui um reframe, 1000. Delete general output DTO. E para a nossa propriedade success, eu passo um throw. O objetivo é simplesmente fazer passar pelo teste.

**[04:12]** Vem aqui, roda, passou. Agora a gente vai lá e finaliza a nossa implementação. Primeiro o que a gente faz? Eu tenho aqui o ID do general que eu quero remover. Então a primeira coisa que eu faço é recuperar ele. Caso ele não exista, a nossa camada de infra tem que ser uma exception. Então eu pego o nosso disk. Verifico. Find by ID. Onde eu passo o ID do general. Através do nosso input. ID. ID, perfeito. Aqui eu tenho o general que eu quero deletar. Eu poderia recuperar dessa forma. Ou aqui eu já passo também, não tem problema. Eu já pego aqui. Uma das razões que não vai dar sucesso é chamar também o nosso delete.

**[05:00]** E o delete, por sua vez, ele já faz essa verificação. Se eu não encontrar esse cara, ele vai lá e estoura uma exception. De not found. Então tem que recuperar ele para depois deletar. Porque fica meio que necessário. Ele retorna um boolean, dizendo se deu certo ou não. Eu passo esse valor aqui. E perfeito. Inclusive aqui no nosso teste, eu tinha até feito aquele find by ID para o nosso mock do repositor. Não preciso. Preciso apenas do nosso delete. E no delete, eu não preciso nem do mock da entidade. Eu tenho apenas um true. Isso simplifica bastante para a gente. Eu posso até remover isso aqui. Já ficou bem mais em fruto. Então no caso que eu estou se falando que deu certo.

**[05:47]** Conto alt r, passou certinho. E eu vou simular caso eu dê erro. O que é que acontece? Ou seja, no caso eu estou verificando apenas se é uma instância desse cara. Mas eu posso verificar também se deu certo. Em this. Assert true. Eu pego aqui o nosso response. Que é do tipo delete. General output true. E tem lá uma propriedade chamada success. Eu rodo de novo. Passa da mesma forma. É o que eu vou fazer. Ou até como eu vou ter dois testes agora. Um para testar se deu falso. Vou jogar isso aqui para um. Duplico isso. Põe nesse caso aqui o nosso delete. Vou testar falso.

**[06:34]** Não deu certo. Vamos ver se deu certo. Vou testar falso. E aqui a gente simplesmente faz um acerto falso. Não precisa testar aqui a instância. Porque já testou lá em cima. Roda esse teste também. Perfeito. Então com isso a gente já usou aqui o nosso use case de delete também.

**[07:22]** Deu de bola. Bora para a próxima aula.

---

← [Testar e implementar o usecase de deletar genre](../m11-usecase-de-generos/f338-m11-a11-testar-e-implementar-o-usecase-de-deletar-genre.md) · [Spies nos testes de unidade de genre](../m11-usecase-de-generos/f338-m11-a13-spies-nos-testes-de-unidade-de-genre.md) →
