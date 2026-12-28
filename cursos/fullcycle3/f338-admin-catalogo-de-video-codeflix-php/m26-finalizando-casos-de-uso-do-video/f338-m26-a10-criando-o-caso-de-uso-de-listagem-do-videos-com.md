---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Finalizando casos de uso do video"
aula: 10
titulo: "Criando o caso de uso de listagem do videos com tdd"
duracao: "07:04"
status: transcrita
conteudo_id: 8739
video_id: "249a3620-44b6-4ec6-b7f8-be581bc68b47"
temas: []
---

# Criando o caso de uso de listagem do videos com tdd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Finalizando casos de uso do video](f338-m26-finalizando-casos-de-uso-do-video.md)

← [Finalizando o caso de uso de listagem do vídeo com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a09-finalizando-o-caso-de-uso-de-listagem-do-video.md) · [Caso de uso de listagem do videos com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a11-caso-de-uso-de-listagem-do-videos-com-tdd.md) →

## Transcrição

**[00:00]** então agora a gente vai criar o nosso use case para a listagem dos vídeos vamos lá, primeira coisa, criar nossa class de teste, posso criar através do item, posso criar manualmente, tanto faz, dá na mesma vou criar novamente manualmente, pois a estrutura de arquivos aqui está bem estrutura de arquivos já está um pouco complexa beleza, aqui dentro de vídeo, vou criar agora o nosso list, vídeos no plural, use case com sufixo, unity, teste beleza, vou copiar aqui o executor do nosso list aqui eu coloco para vídeos e bora lá, vou dar uma limpada aqui, remover tudo que por enquanto não faz sentido para este vamos criar o nosso primeiro teste public function, prefixo teste, list all list paginate e primeira coisa que a gente vai fazer, definir o nosso use case, o nosso use case vai ser o list vídeo list videos use case vamos criar aqui o nosso use case recebe new list video use case, depois eu defino o construtor dele, mas por ora eu quero simplesmente definir aonde vai ficar esse cara

**[01:42]** ele vai ficar dentro de var use case, dentro de vídeo dentro de vídeo, a gente já tem um list, agora eu posso ter um list all list paginate, list vídeos, listes vou chamar aqui de all, por exemplo depois eu comecei a chamar melhor, eu renomeio beleza, hoje vamos escrever essa classe olha o pessoal está me incomodando, vou chamar de list vídeos bem redundante, mas ok vamos definir onde vai ficar, vai ficar dentro de source, use case vídeo, dentro de vídeo, agora a gente vai ter o nosso list vídeos list vídeos, com o nome de list vídeos use case perfeito namespace eu copiei aqui do nosso teste nome da classe também já parou de dar erro aqui, e só pra gente rodar o teste, podia ter rodado antes e depois vou chamar assert true passou, maravilha

**[03:24]** a estrutura do nosso teste está ok e eu já vou definir também o construtor dele ainda dá tempo de construir e criar o construtor então aqui no construtor vai ter um parâmetro chamado, ou seja um argumento um atributo, um repositório e eu tenho que marcar o repositório, vou pegar aqui do nosso list vai mudar um pouco o repositório aqui, mas na realidade lembrei de uma coisa importante a gente vai ter uma trait que nós escrevemos lá no nosso módulo de use case de listagem dos castmembers onde a gente constrói a trait já com o mock de pagination que é o que a gente vai precisar, onde ele já moca um pagination interface, ou seja, já tem um retorno na realidade ele tem um retorno, eu tenho que criar um mock normalmente mas o retorno mesmo da pagination a gente já tem pronto, então posso aproveitar este cara daqui que vai facilitar bastante pra gente ele ainda tem uma dinâmica onde eu posso passar os dados que eu quero mocar ou seja, eu quero fazer um teste de paginação com dados ou seja, um teste de paginação sem dados, então tudo isso já tem pronto vou precisar mocar o nosso repositório sim aqui fica mais fácil, pequeno repositório eu passo qual repositório que eu vou estar mocando e o método é o paginate posso falar que vai ser chamado uma vez e no retorno aqui a gente pega o nosso mock, se eu tenho que utilizar essa trait use case trait vamos usar ela aqui

**[05:05]** importou bonitinho, e a partir de agora eu já posso utilizar este método aqui mock pagination perfeito e aqui eu passo o nosso mock do repositório importar aqui o nosso mockery já fechei ele aqui, posso fechar aqui embaixo também mockery closed não esqueça, normalmente eu tenho um manito que é este close aqui mas é importante fazer, porque as vezes tem uns bugs que passam por conta deste close beleza, ok se eu rodar agora vai falhar tem que falhar mesmo para fazer passar, vou criar o nosso construtor definir nossa propriedade privada e vai ser do tipo o nosso mock aqui, que é o videorepositório interface eu chamei este parâmetro de repositório sempre confira aqui para ver se ficou certinho e está pronto até que aqui já não estou dando erro mais importar aqui o nosso repositório rodo de novo vamos ver por que agora estou dando um erro no método paginate agora é por causa do nosso spies lá, porque eu já coloquei spies nele

**[06:47]** estou garantindo ele foi chamado uma vez, mas foi chamado zero mas veja que no construtor em si, está ok se você quiser fazer passar, comenta aqui por enquanto CTRL F e está passando e beleza

---

← [Finalizando o caso de uso de listagem do vídeo com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a09-finalizando-o-caso-de-uso-de-listagem-do-video.md) · [Caso de uso de listagem do videos com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a11-caso-de-uso-de-listagem-do-videos-com-tdd.md) →
