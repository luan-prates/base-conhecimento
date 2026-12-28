---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Tratativas de erros"
aula: 2
titulo: "Standard Error Model vs Rich Error Model"
duracao: "02:44"
status: transcrita
conteudo_id: 15716
video_id: "3fb9e3f7-82e4-4204-950b-18f3a0201bc9"
temas: []
---

# Standard Error Model vs Rich Error Model

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Tratativas de erros](f407-m05-tratativas-de-erros.md)

← [Introdução](../m05-tratativas-de-erros/f407-m05-a01-introducao.md) · [Status Codes](../m05-tratativas-de-erros/f407-m05-a03-status-codes.md) →

## Transcrição

**[00:00]** Pessoal, antes de nós visualizarmos essa lista de status codes, vamos falar sobre o modelo de erros padrão do gRPC ou o Standard Error Model. Nós temos nesse modelo o retorno de um código de erro mais uma mensagem descrevendo o erro que aconteceu. No exemplo que nós vimos na aula anterior, o nosso server retornava um status 1, que significa requisição cancelada, e retornava também uma mensagem dizendo tempo limite insuficiente ou algo do tipo. Então, esse é o modelo padrão do gRPC. Funciona em qualquer linguagem e funciona para qualquer formato que nós estivermos utilizando. Não precisamos necessariamente estar utilizando o protocolo buffer. Porém, nós temos uma limitação. Nós não podemos enviar mais detalhes do erro, nós não podemos enviar um objeto, por exemplo, indicando quais os campos que não estão formatados corretamente como acontece em muitos cenários. Por isso, o Google especificou aqui um novo modelo para a tratativa de erros, para informar esses erros, que é o Reach Error Model, ou seja, o modelo de erros para informar esses erros que é o rich error model ou seja o modelo de erros enriquecido onde nós podemos informar mais detalhes nós podemos informar no status code podemos enviar uma mensagem de erro mas podemos também enviar um objeto descrevendo todos esses erros porém esse modelo ele é suportado somente quando nós estamos trabalhando com protocol buffer então caso você utilize algum outro formato, você não pode utilizar esse modelo e esse daqui vai ser o modelo que nós iremos utilizar em alguns cenários, porque nós vamos querer validar os campos, como eu já mencionei e informar ao client o porquê que aquele campo não está

**[01:42]** formatado corretamente, ou quais são os campos que não estão formatados corretamente, ou seja, qual for a informação que você deseja enviar. Então, esses detalhes podem seguir qualquer formato, mas existem algumas especificações recomendadas de acordo com o erro que você está tratando, que você está devolvendo. Certo? Então, nós falaremos mais sobre esses modelos e entenderemos mais na próxima aula. Essa aula foi só para nós entendermos que existem esses dois modelos de erro do gRPC. Na verdade existe o modelo padrão que é suportado pelo gRPC de uma forma geral e existe esse outro modelo que é suportado somente quando nós trabalhamos com o protocol buffer. E eu li na documentação também que às vezes pode haver uma incompatibilidade entre certas linguagens, porém eu vi que isso é algo muito específico, eu acho que a maioria das linguagens já estão bem padronizadas no que se refere a esse modelo de erros.

**[02:42]** Vejo você na nossa próxima aula.

---

← [Introdução](../m05-tratativas-de-erros/f407-m05-a01-introducao.md) · [Status Codes](../m05-tratativas-de-erros/f407-m05-a03-status-codes.md) →
