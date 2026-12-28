---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Notification Pattern"
aula: 9
titulo: "Acoplamento no domínio"
duracao: "02:09"
status: transcrita
conteudo_id: 8364
video_id: "55e40725-cad5-4793-a2ef-19d0776de853"
temas: []
---

# Acoplamento no domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Notification Pattern](f338-m21-notification-pattern.md)

← [Criando exception personalizada do notification pattern](../m21-notification-pattern/f338-m21-a08-criando-exception-personalizada-do-notification.md) · [Definindo padrões de validação de forma desacoplada](../m21-notification-pattern/f338-m21-a10-definindo-padroes-de-validacao-de-forma.md) →

## Transcrição

**[00:00]** Agora a gente vai trabalhar com validações mais complexas, então um ponto extremamente crítico e que agora dá margem para muitas discussões, algumas legais, outras talvez nem tanto, é o seguinte, nós vamos validar agora título, descrição, mídia, tem várias coisas que a gente tem que validar e são coisas bem complexas, então tem várias validações que a gente pode testar aqui, por exemplo, o título, ah o título é 10 caracteres, 20 caracteres, não pode ser nulo e assim por diante, o mesmo vale para mídia, para arquivos e coisas do tipo, eu poderia seguir naquela mesma pegada que a gente já estava fazendo, utilizando ali um Domain Validation, um Cronoplast, onde eu crio todas as minhas validações manuais, mas pensa o seguinte, você vai estar recriando a roda, e isso seria um trabalho que você nunca terminaria, porque hoje eu tenho uma validação, amanhã o software tem outra necessidade, eu tenho que criar mais validações, e quando a gente para pensar em questões de validações, já existem soluções que fazem isso, que fazem isso muito bem, aí talvez você pense, poxa, mas eu vou trazer uma solução, é um package, um recurso externo para dentro do meu domínio, aí agora entra um ponto importante que é onde eu quero pegar aqui, a gente vai sim utilizar uma solução, utilizar a solução do próprio Largo, óbvio, mas a gente tem que utilizar de uma forma que eu não vou acoplar essa solução dentro do meu domínio, eu vou utilizar ela, mas de forma que ela fica descartável, em qualquer momento eu falo, não, eu não quero mais utilizar as validações do Largo dentro do meu domínio, mas presta atenção que a gente vai utilizar de forma bem inteligente, qualquer hora que eu falo, não quero mais utilizar essas validações dentro do meu domínio, eu troco uma pela outra e vida que segue, então não tem erro quanto a isso, então antes de achar que está errado, ou vou trazendo o acoplamento para

**[01:43]** dentro do meu domínio, não se preocupa porque a forma como a gente vai fazer, eu vou fazer orientado, seguindo exatamente como o Soled manda, onde a gente vai trabalhar com interfaces e não com a implementação real, eu deixo essa opção, dessa validação que a gente vai implementar aqui, de uma forma que ela se torna totalmente descartável e mudável, ou seja, eu mudo ela a qualquer momento, sem impactar no meu domínio, então é exatamente o que a gente vai aplicar a partir de agora, então abre tua mente e vamos que vamos.

---

← [Criando exception personalizada do notification pattern](../m21-notification-pattern/f338-m21-a08-criando-exception-personalizada-do-notification.md) · [Definindo padrões de validação de forma desacoplada](../m21-notification-pattern/f338-m21-a10-definindo-padroes-de-validacao-de-forma.md) →
