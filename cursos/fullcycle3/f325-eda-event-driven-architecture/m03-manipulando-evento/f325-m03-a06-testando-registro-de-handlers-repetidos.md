---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Manipulando evento"
aula: 6
titulo: "Testando Registro de Handlers Repetidos"
duracao: "01:48"
status: transcrita
conteudo_id: 10344
video_id: "a5c576fb-c5a6-435f-880d-7ef91a76db11"
temas: []
---

# Testando Registro de Handlers Repetidos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Manipulando evento](f325-m03-manipulando-evento.md)

← [Testando Register](../m03-manipulando-evento/f325-m03-a05-testando-register.md) · [Implementando e testando metodo Clear](../m03-manipulando-evento/f325-m03-a07-implementando-e-testando-metodo-clear.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente conseguiu fazer esse primeiro teste, a gente tem que fazer esse teste dar erro. Então como que nós podemos fazer? Eu vou criar uma função. Olha só o meu copilot, ele já até adivinhou o que eu ia fazer, ele escutou o final do outro vídeo. A gente quer testar um handler, registrar o mesmo handler duas vezes, para ver o que acontece. Então vamos ver aqui se ele nosso consegue ajudar aqui. Aqui não é para ter nenhum erro, eu vou ter que ter um cara registrado. Agora, eu vou tentar registrar o mesmo amigo aqui e a gente tem que receber aquela mensagem de erro e ter apenas um cara registrado.

**[00:50]** É basicamente isso mesmo que o copilot fez, é o que eu queria. A primeira vez que eu registro não dá erro e eu tenho um handler registrado. A segunda vez que eu faço, mas eu tento registrar o mesmo handler, o que vai acontecer é para ele encontrar erro, ou seja, o erro que já está registrado, que é o erro que eu coloquei aqui em cima, tem que ser igual ao erro que ele vai retornar. Se for igual é porque está dando erro e no final das contas eu só posso ter um item registrado aqui para mim. Então deixa eu dar um run test e passou aqui para mim. Então eu estou feliz, estou contente, tudo funcionando, maravilha então.

**[01:36]** No próximo vídeo a gente vai implementar outros métodos bem simples, a gente pode fazer o clear, a gente pode fazer o rest, isso aí é bem tranquilo, vamos deixar os mais complexos por último. Então vamos nessa.

---

← [Testando Register](../m03-manipulando-evento/f325-m03-a05-testando-register.md) · [Implementando e testando metodo Clear](../m03-manipulando-evento/f325-m03-a07-implementando-e-testando-metodo-clear.md) →
