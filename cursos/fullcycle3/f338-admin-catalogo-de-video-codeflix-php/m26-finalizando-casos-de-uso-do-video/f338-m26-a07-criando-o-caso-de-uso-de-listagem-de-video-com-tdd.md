---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Finalizando casos de uso do video"
aula: 7
titulo: "Criando o caso de uso de listagem de vídeo com tdd"
duracao: "06:17"
status: transcrita
conteudo_id: 8736
video_id: "f5b7bfcc-dcbe-4d2c-9fef-8cd022423e32"
temas: []
---

# Criando o caso de uso de listagem de vídeo com tdd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Finalizando casos de uso do video](f338-m26-finalizando-casos-de-uso-do-video.md)

← [Melhorando os testes unitários do caso de uso de atualização de vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a06-melhorando-os-testes-unitarios-do-caso-de-uso-de.md) · [Definindo o comportamento do caso de uso de listagem do vídeo com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a08-definindo-o-comportamento-do-caso-de-uso-de.md) →

## Transcrição

**[00:00]** Então agora vamos finalizar aqui os nossos use case de vídeo. Então nós temos o de listagem de todos os vídeos, nós temos o de listagem de um single vídeo, temos o cadastro de auto ok, o update ok e falta também o de remover um vídeo. Então vamos agora trabalhar com esses intentes também, ou seja, criar esses use case para definir cada intenção. Então, vamos começar obviamente pelo teste, para seguir aqui o nosso TDD. Posso criar o nosso teste unitário a partir do artan, não tem problema, ou posso criar manualmente. Se for criar manualmente, como já tem uma estrutura de diretórios aqui bem definidas, acho interessante criar manualmente. Então, deixa eu criar aqui o nosso listVideoUseCase listVideoUseCase.unit.test Vou copiar aqui o nome do arquivo e vou criar a classe com esse mesmo nome.

**[01:05]** Vou copiar aqui o namespace de algum outro, só para adiantar. Clique em Extended Test Case. E o nosso teste está feito. Agora a gente tem que definir qual é o comportamento do nosso use case. Então, a primeira coisa a gente vai fazer para o nosso use case de listagem é definir qual vai ser o namespace dele, onde vai ficar o nosso use case de listagem. Vou dar um use nele já. Ele vai ficar dentro de core, dentro de use case, dentro de vídeo.

**[01:51]** Aí dentro de vídeo a gente vai subdividir para ficar dentro de list, ou de listagem. Eu vou chamar de list com o mesmo nome que está aqui do nosso teste, só que sem o sufixo unit test. Então list, vídeo, no caso vídeo no singular, use case. Perfeito. Beleza. Então agora eu vou criar essa classe para seguir o nosso passo bem, Baby Steps. Então agora vem aqui dentro de source, dentro de use case, exatamente no path que eu defini, dentro de vídeo, e aqui dentro de vídeo eu vou criar então essa classe. Então aqui eu vou criar dentro de list. Perfeito. Defino o namespace. Colocar o namespace dela. Está definido aqui o nosso teste.

**[02:43]** Colocar o nome da classe. Está definido também o teste. Então o teste vai determinar como vai ficar. Beleza. Então o primeiro passo está pronto. Então vamos criar aqui o nosso teste. Esse teste aqui, o nosso próprio listagem em si, a gente pode até se inspirar em outros, como por exemplo no listagem aqui de cache members. Vamos ver o que a gente tem aqui, no list 5, porque a ideia vai ser essa mesma. A mesma ideia aqui. Então veja, nós criamos aqui um id, para simular que vai ser o nosso detail de entrada, aí aqui a gente simula a entidade, o produto que a gente precisa dela, que no caso é o id, o create asset, ok. Criamos aqui um mock do repositório, criamos aqui o nosso mock do detail de entrada, e utilizamos aqui o nosso método execute, etc.

**[03:36]** Beleza. Então a primeira coisa que eu vou fazer aqui, depois eu defino o construtor, tudo o que precisa, por exemplo aqui no construtor a gente já definiu que eu vou espaçar o repositório. Então vamos criar o nosso primeiro teste. public function testList O teste list está ok. Então vamos criar aqui o nosso list, new, com useCase, recebe new list useCase, já vou definir aqui no construtor, eu vou ter um parâmetro chamado repositor, que vai receber justamente o repositório que nós vamos utilizar.

**[04:24]** Então eu já posso criar um mock desse repositório, eu posso criar um método aqui separado, private function mockRepositor Então já vamos mockar o repositório, então para isso eu vou utilizar a nossa classe mockery, return mockery, vamos criar um mock, aí eu não vou mockar a implementação em si, mas sim um std class, e aqui eu passo a interface, qual que é a interface? é o videoRepositorInterface. Pronto, mock básico está feito. Obviamente depois tem alguns métodos que a gente tem que definir e tudo mais, mas o mock em si é isso. Então eu já passo o nosso stdSmocker, mockRepositor, então agora que eu já defini o nosso mock aqui, deixa eu ver o que tem de erro, agora eu venho aqui, já faço a definição dele, public function construct, e aqui no construtor, defini a nossa propriedade, pode ser privada mesmo, ela vai ser do tipo videoUsersInterface, videoUsersInterface com o nome repositor, que é o nome que o nosso teste mandou, então veja que o teste está guiando exatamente como tem que ser.

**[05:52]** Pronto, só falta importar essa classe, e já está ok. Só para a gente ir validando, eu podia obviamente ir rodando os testes aqui para cada final de ciclo, mas para rodar um teste agora tem que passar, diz, assert true, só para ter uma assertão, assert true, ctrl alt r, passou, maravilha, pronto, está passando, é exatamente o que a gente precisa.

---

← [Melhorando os testes unitários do caso de uso de atualização de vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a06-melhorando-os-testes-unitarios-do-caso-de-uso-de.md) · [Definindo o comportamento do caso de uso de listagem do vídeo com tdd](../m26-finalizando-casos-de-uso-do-video/f338-m26-a08-definindo-o-comportamento-do-caso-de-uso-de.md) →
