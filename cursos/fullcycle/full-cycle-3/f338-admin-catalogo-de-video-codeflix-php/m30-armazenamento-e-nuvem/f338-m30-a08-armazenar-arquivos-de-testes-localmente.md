---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Armazenamento e nuvem"
aula: 8
titulo: "Armazenar arquivos de testes localmente"
duracao: "02:28"
status: transcrita
conteudo_id: 9010
video_id: "24b387a3-8760-4dd4-87b0-9811bb2a6f81"
temas: []
---

# Armazenar arquivos de testes localmente

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Armazenamento e nuvem](f338-m30-armazenamento-e-nuvem.md)

← [Fazer upload para nuvem da google com o laravel](../m30-armazenamento-e-nuvem/f338-m30-a07-fazer-upload-para-nuvem-da-google-com-o-laravel.md) · [O que precisamos testar no teste de integração dos casos de usos de vídeo](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a01-o-que-precisamos-testar-no-teste-de-integracao.md) →

## Transcrição

**[00:00]** Algo que pode ser interessante de fazer depois, é criar um teste específico que muda ali as nossas variáveis de ambiente e, por exemplo, faz um teste onde ele faz o upload em nuvem. Poderia, pode ser um teste interessante, a gente pode depois pensar nessa dinâmica. Mas por ora, o que é interessante a gente fazer? Inclusive a gente já fez na última aula, onde nós fizemos aqui um teste para verificar se realmente está fazendo upload para nuvem e realmente fez, funcionou perfeito. Porém um teste, não é interessante a gente toda vez só dar um teste, como vai dar várias vezes, e ele mandar esses arquivos para nuvem. Então, o que nós podemos fazer para reduzir a latência, reduzir, porque quando a gente abre o teste tem que ser rápido, mas principalmente reduzir gastos, porque quando você está enviando aqui, você está consumindo recursos, está utilizando o serviço da Google de armazenamento. Então, o que a gente pode fazer? Forçar nossos testes para armazenar o arquivo, independente da configuração que está setada, mas os testes em si eu quero que armazenem local.

**[00:51]** Então, independente da configuração para o nosso pontônio, para armazenamento de arquivos, que no caso já está de full, para mandar para nuvem, os testes eu quero que fiquem local. Então, o que a gente tem que fazer? Eu tenho que vir aqui, e pegar o nosso phpUnit, veja que nós temos nossas variáveis de ambiente, e eu posso setar uma variável de ambiente de full para o phpUnit, lembrando que se tiver uma variável de ambiente no próprio ambiente, não no .href ou .env, ele vai pegar a variável de ambiente no arquivo, ou seja, vai pegar a variável de ambiente disponível no ambiente, e vai respeitar o que tiver aqui. Então, o que determina se um arquivo vai mandar local ou para nuvem? É justamente essa variávelzinha que está no nosso .env, vou abrir aqui, essa fileSystemDiscs, então vou criar ele, não ctrl etc para baixo, vou clicar essa linha aqui, vou criar nosso fileSystemDiscs, e jogar o valor dele para local, então veja que o nosso teste, o fileSystemDiscs é local, você inclusive vai poder até verificar aqui, ele vai armazenar os arquivos local, normalmente, então eu vou aqui no storage, app, vou deletar o diretório vídeo, só para a gente ver que realmente vai criar ele aqui local, e não em nuvem, e eu vou agora dar um ctrl alt L, para rodar todos os meus testes, vamos ver que isso vai funcionar como eu queria.

**[02:12]** Veja que está bem rápido, porque se fosse mandar para nuvem, a gente viu que o processo demora, e criou aqui o nosso diretório vídeo, criou e deletou os arquivos, enfim, rodou os testes local, e é assim que tem que ser, então fez isso, a gente resolveu um grande problema, ou seja, um grande gargalo que a gente poderia ter.

---

← [Fazer upload para nuvem da google com o laravel](../m30-armazenamento-e-nuvem/f338-m30-a07-fazer-upload-para-nuvem-da-google-com-o-laravel.md) · [O que precisamos testar no teste de integração dos casos de usos de vídeo](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a01-o-que-precisamos-testar-no-teste-de-integracao.md) →
