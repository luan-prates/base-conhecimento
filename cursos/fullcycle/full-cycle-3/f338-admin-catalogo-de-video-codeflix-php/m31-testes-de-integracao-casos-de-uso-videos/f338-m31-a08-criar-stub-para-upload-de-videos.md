---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 8
titulo: "Criar stub para upload de vídeos"
duracao: "04:13"
status: transcrita
conteudo_id: 9001
video_id: "4700811b-10b0-4b45-b2bc-e71422fb45dd"
temas: []
---

# Criar stub para upload de vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Usar provider para variar as possibilidades dos testes com arquivos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a07-usar-provider-para-variar-as-possibilidades-dos.md) · [Criar stub para evento de vídeo](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a09-criar-stub-para-evento-de-video.md) →

## Transcrição

**[00:00]** Agora a gente precisa fazer algo que é extremamente importante, o que é que acontece? Nosso teste aqui de integração do UseCase, toda vez que a gente vai rodar o teste aqui, ele está criando vários e vários arquivos, o upload em si já funciona, porque a gente já tem um teste específico para upload, então eu estou em paz em relação a isso, mas nesse teste aqui a gente não tem que necessariamente fazer o upload de um arquivo, eu posso simular esse processo, no caso aqui a gente não precisa mockup, porque a gente está em um teste de integração, então o que a gente faz para resolver isso? Nós podemos criar um stub, o stub basicamente vai ter a implementação de toda a questão de upload de arquivos, mas ele não vai efetivamente fazer o upload, ele simplesmente vai simular o upload. Então aqui, ao invés de injetar, tanto aqui no nosso FireStorage, ao invés de injetar aqui a própria interface ou a própria implementação que faz o upload, e aqui o mesmo vale para o evento, a gente vai criar um stub, então vamos criar primeiramente o nosso stub de FireStorage.

**[00:51]** Então eu vou criar esse stub aqui na rede do meu projeto, aqui dentro de testes, aqui dentro de testes eu vou criar um novo diretório, chamado de stubs, vou deixar tudo aqui, e eu então vou criar o nosso FireStorageStubs, não precisa ter o sufixo test, vou deixar com FireStorageStub, igual a. O UploadFiles também, vou deixar um nome bem mais clarente, vou chamar aqui de UploadFiles, nome que distraz da forma pouco importante. Vamos implementar ele aqui, colocar o namespace, como a gente deixou aqui na rede de testes, então ficou dentro de testes, com o nome de Stubs, o nome da class é UploadFilesStubs, mesmo UploadFilesStubs, perfeito.

**[01:48]** O parche agora está mais atrapalhando que ajudando. O que esse stub precisa fazer? Lembra que a nossa interface de upload de arquivos é essa aqui, o FireStorageInterface, então o nosso stub precisa implementar essa interface, para ter os métodos que ele tem. Como ele vai simular a classe concreta, então ele precisa ter isso. Então importa que a nossa interface, a partir de agora a gente precisa implementar todos os métodos dessa interface, no caso são esses dois aqui, vamos criar aqui, vamos criar aqui o nosso store primeiro, e o store retorna string, o que a string vai ser? Simplesmente o pref. No caso eu preciso retornar o pref? Óbvio que não, simplesmente retorno aqui, posso pegar o próprio pref que me devolveu, e no delete eu simplesmente implemento e não faço nada, porque simplesmente não tem nada.

**[03:05]** Então o nosso stub está criado, e agora o que a gente faz? Eu venho aqui ó, onde está implementando a nossa, a gente está injetando aqui a nossa interface, e ele está injetando de certa forma a classe concreta, através do bind, eu venho aqui e injeto o nosso stub, ele faz a mesma coisa, então eu pego aqui o nosso upload files stub, importei, e pronto, vamos ver se vai dar certo, ctrl alt f, veja continua passando da mesma forma, porém agora não vai fazer o upload de arquivos, então aquele diretório nosso aqui de testes, nosso storage, veja que estava ficando bem grandizinho, agora não tem esse problema mais, a gente pode ter inclusive um novo teste, eu vou deletar aqui ó, todos esses arquivos, perfeito, deletou, roda aqui de novo, você vê que ele não vai criar nada, e não tem que criar mesmo, funcionou certinho, e o stub resolveu esse caso pra gente, é isso aí, e bora pra nossa próxima aula.

---

← [Usar provider para variar as possibilidades dos testes com arquivos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a07-usar-provider-para-variar-as-possibilidades-dos.md) · [Criar stub para evento de vídeo](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a09-criar-stub-para-evento-de-video.md) →
