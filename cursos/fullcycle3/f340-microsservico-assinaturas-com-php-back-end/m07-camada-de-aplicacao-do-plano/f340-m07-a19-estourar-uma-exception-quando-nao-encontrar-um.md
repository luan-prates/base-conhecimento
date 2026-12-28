---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 19
titulo: "Estourar uma exception quando nao encontrar um plano"
duracao: "05:14"
status: transcrita
conteudo_id: 12803
video_id: "34b0a6f5-70b9-4147-a6dd-4da557c1ea9e"
temas: []
---

# Estourar uma exception quando nao encontrar um plano

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Finalizando caso de uso de editar plano parte final](../m07-camada-de-aplicacao-do-plano/f340-m07-a18-finalizando-caso-de-uso-de-editar-plano-parte.md) · [Criando e testando o caso de uso de remover um plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a20-criando-e-testando-o-caso-de-uso-de-remover-um.md) →

## Transcrição

**[00:00]** O que a gente vai fazer agora? Quando eu tentar, por exemplo, chamar o nosso método findById aqui, do repositório, e esse cara não existir, eu quero que o repositório store um exception. Então, a gente tem que validar isso. Vamos validar esse carinha. Eu preciso fazer esse cara aqui, tanto aqui, ou, eu posso fazer ele aqui, ou nesse outro teste que faz até mais sentido, por exemplo, nesse getPlan. Porque o seu teste está aqui, teoricamente já tem todos. Então, eu faço um teste, vou chamar aqui de showTrueNotFoundException. Perfeito. Então, aqui, eu vou pegar o nosso useCase, vamos trabalhar na brincadeira aqui.

**[00:58]** Então, eu estou colocando o nosso carinha, chamei o nosso findById. Beleza. Só que esse cara vai retornar um exception pra gente. Então, em return, eu faço um trueException. Aqui eu passo qual exception eu quero pra ele estourar. Então, aqui eu estouro um newNotFound, que é intNotFound. A gente já tem essa entidade que é intNotFound. Cadê os exceptions?

**[01:52]** Tantas coisas. Cadê? Cadê? Temos aqui o nosso seed word, domain, exceptions, intValidateException. Olha, só não tem um exception pra notFound. Vou chamar de intNotFoundException. Maravilha. Então, quando eu não encontrar uma entidade, eu quero que ele me retorne essa exceção, especificamente essa. Então, esse cara aqui vai retornar pra mim um intNotFoundException. Uma mensagem em pleno notFound. Beleza. Então, é o que importa aqui pra mim. Beleza. UseCase.

**[02:42]** E aqui o nosso UseCase. Chamo Execute. No Execute, eu preciso passar aqui o nosso input. Eu passo um id qualquer. E esse cara aqui vai todo dia retornar pra mim uma exceção. E aqui eu só verifico se está estourando um false. E eu verifico se estourou essa exceção. Basicamente isso. A nossa exceção é garantir que realmente está estourando um exception. No modo aqui, ele tem que passar. Vê? Passou. Por que passou? Porque quando eu tento recuperar um valor que não existe, ele estoura um exception. E esse mesmo carinha aqui, eu posso trazer pra cá também. Porém, aqui eu vou utilizar o nosso DitO.

**[03:34]** Embora vai ficar redundante. Pegar nosso Exception. E aqui o nosso Edit. Em UseCase. Só pra garantir que realmente está estourando um exception. Mova aqui pro Store. Chamo FindById. No Execute, agora a gente passa um Edit para o DitO. Pegar aqui o nosso Edit para o DitO. Passa esse DitO. Maravilha. E ele tem que estourar um exception.

**[04:22]** Vamos ver se ele continua estourando um exception. Estourou. Perfeito. Isso é importante. Quando o nosso DitO, ou seja, o repositório que implementou esse cara, estourar um exception, a gente não está segurando isso. Por que? Isso garante o quê? Se eu vier aqui e fizer um try, isso quer dizer que está errado. E eu travei o exception. Ou seja, não deixei o exception subir. Eu tenho que deixar o exception subir. Então, se eu meto um try ali, vamos avisar do AliveMatch um try ali, ele já quebra. Porque eu travei nosso exception. E não tem que travar esse exception. Esse exception tem que deixar ele subir. Então, com isso, a gente garantiu que quando o domínio, ou seja, o repositório estourou um exception puro e não encontrou o registro, a gente deixou esse cara subir e ficou tudo certo. Então é isso aí e bora continuar.

---

← [Finalizando caso de uso de editar plano parte final](../m07-camada-de-aplicacao-do-plano/f340-m07-a18-finalizando-caso-de-uso-de-editar-plano-parte.md) · [Criando e testando o caso de uso de remover um plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a20-criando-e-testando-o-caso-de-uso-de-remover-um.md) →
