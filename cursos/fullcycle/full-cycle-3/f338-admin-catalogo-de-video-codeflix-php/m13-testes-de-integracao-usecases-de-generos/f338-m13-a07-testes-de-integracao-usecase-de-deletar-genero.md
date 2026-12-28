---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração usecases de gêneros"
aula: 7
titulo: "Testes de integração usecase de deletar gênero"
duracao: "03:12"
status: transcrita
conteudo_id: 8039
video_id: "8d9bb794-239b-40b5-9b18-e79e32002bf4"
temas: []
---

# Testes de integração usecase de deletar gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração usecases de gêneros](f338-m13-testes-de-integracao-usecases-de-generos.md)

← [Testes de integração usecase de atualizar gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a06-testes-de-integracao-usecase-de-atualizar-genero.md) · [Boas vindas ao módulo api e testes e2e de gêneros](../m14-api-de-generos-e-testes-e2e/f338-m14-a01-boas-vindas-ao-modulo-api-e-testes-e2e-de-generos.md) →

## Transcrição

**[00:00]** Para finalizar o nosso teste de integração dos nossos Use Cases, agora falta só o de Delete. Embora ele já é testado, entre aspas, porque lá no nosso repositório já tem esse teste, então agora a gente vai fazer um teste aqui novamente, para ter uma cobertura ainda maior. Então eu vou roupear aqui do nosso próprio List, esse aqui, que fica mais fácil para a gente. Peguei esse arquivo, dou um Ctrl Shift S, vou salvá-lo com o nome de DeleteGeneralUsablesTest e aqui vamos mudar. Mudou o nome do arquivo, o arquivo já está mudado, agora vou mudar o nome da classe também. Aqui eu vou utilizar o nosso Use Case de Delete, então eu vou criar um new jar no banco, não precisa ter essas categorias, eu nunca li categoria na verdade, é Inuditio de Entrada, vou ver aqui o Inuditio de Outra Entrada, que é o nosso General Input, onde eu passo o ID do General, que é um ID válido, e ele me retorna o General, está certo, não retorna o General, retorna True ou Falso, indicando se deu certo ou não.

**[01:17]** Se eu estalar aqui, esse Execute, ele me retorna um DeleteOutput.to, que tem essa propriedade Success, com boolean indicando se deu certo ou não. Então o que a gente pode fazer aqui, posso aplicar aqui no Asset, True, TextResponseSuccess, só isso, já está mais do que o suficiente, indicando que realmente ele retornou com sucesso, mas a gente também pode verificar, embora já tenha esse teste no próprio teste do repositório, então o que eu faço em Asset, SoftwareDeleted, verifico se foi deletado a tabela de General, o valor cuja o ID seja esse daqui, vou verificar se realmente deletou no banco, beleza, óbvio, deletou com sucesso, está certinho, vou duplicar esse método aqui, vou mudar aqui o nome, testeDelete, e agora vamos testar aqui o nosso exception, esse exception aqui eu também não preciso testar, porque a gente vai fazer esse exception que ela estoura na camada de baixo, aqui na másgina, então vai ficar repetido, de certa forma a gente já tem a cobertura aqui, enfim, se você quiser fazer, pode fazer, mas não vai mudar em nada, a gente já tem essa cobertura de teste, e quem não faz isso, estoura esse

**[02:59]** exception, não é o nosso UseCase, e sim a camada de baixo, lá já tem o teste, então está tudo em paz, falar todos os testes para desencarga de consciência, 100%, então é isso aí, e bora para as nossas próximas aulas.

---

← [Testes de integração usecase de atualizar gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a06-testes-de-integracao-usecase-de-atualizar-genero.md) · [Boas vindas ao módulo api e testes e2e de gêneros](../m14-api-de-generos-e-testes-e2e/f338-m14-a01-boas-vindas-ao-modulo-api-e-testes-e2e-de-generos.md) →
