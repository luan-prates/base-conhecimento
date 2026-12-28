---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases vídeo"
aula: 15
titulo: "Finalizar o dto de cadastro de video"
duracao: "03:50"
status: transcrita
conteudo_id: 8572
video_id: "d463cd5b-bd13-4c67-b257-8ab17c04a61e"
temas: []
---

# Finalizar o dto de cadastro de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases vídeo](f338-m23-use-cases-video.md)

← [Proposta de refactor entidades e repositórios](../m23-use-cases-video/f338-m23-a14-proposta-de-refactor-entidades-e-repositorios.md) · [Finalizar o dto de saída de vídeo com null safe](../m23-use-cases-video/f338-m23-a16-finalizar-o-dto-de-saida-de-video-com-null-safe.md) →

## Transcrição

**[00:00]** Então agora nós vamos continuar o nosso processo de finalização do user case e de criação de um novo vídeo e também todo o processo de refactor. Lembrando que esse processo de refactor aqui tem que ser justamente porque a lógica que a gente vai utilizar neste user case, ela vai ser utilizada em outros user case também. Entra um ponto bem importante sobre reutilização de código. Como a gente trabalha com reutilização que, neste caso, faz muito sentido, tem que tomar muito cuidado também, porque, ou seja, repetição acidental, quando não tem necessidade, o que é a repetição que você realmente precisa repetir. Se você faz uma repetição de código, ou seja, repete algo, mas que tem a possibilidade de mudar para um motivo diferente, faz sentido, por exemplo, um DTO de saída, ele pode mudar para um motivo diferente, então, neste caso sim, cada user case precisa ter o seu user case, ou seja, precisa ter o seu DTO de saída.

**[00:50]** Mas, agora, se toda a nossa lógica, ela não tem motivos para mudar, ou seja, é uma repetição não acidental, aí sim a gente pode pensar em formas de aproveitar isso, e eu vou pensar exatamente nessa estratégia, utilizando alguns patterns que a gente vai aplicar ainda neste módulo. Então, vamos aqui no nosso core, o use case de vídeo, e vamos ver como está o nosso user case de criação. Ele está bem verboso, obviamente a gente vai reestruturar tudo isso aqui, mas antes de partir para realmente para o que a gente precisa, para pensar a intenção de refletor deste user case e dos demais que vão vir, eu vou finalizar aqui as features que precisa. Então, eu vou vir aqui no nosso DTO de Android, primeiramente, e vou colocar aqui mais informação que a gente recebe, quando eu vou cadastrar um user case, ou seja, vou cadastrar um novo vídeo.

**[01:43]** Então, as informações aqui estão ok, general, a gente já deixou o que é obrigado para informar, o array de journals, aí também a gente vai ter a opção para fazer o upload de vídeo, aí aqui tem quatro tipos de mídia que a gente vai receber, vamos ter o upload de vídeo, o vídeo do vídeo, que é a mídia do vídeo, posso até chamar de media file, vou botar aqui no nosso próprio vídeo, então veja, nós temos o video file, que é o que a gente está recebendo aqui, vídeo file, aí eu posso receber também o trailer file, o banner file, que já é um tipo de image, mas no final das contas é toda a mesma coisa, toda eu vou receber um array com os dados de informação para o upload daquele arquivo, então eu tenho que duplicar essas opções, ou seja, eu posso receber aqui um video file, o que mais?

**[02:35]** O trailer file, porque a gente tem que usar o upload quando recebe essas informações, e mesmo que a gente não faça o upload, já que essas informações são opcionais, é interessante deixar essa lógica desenhada para a gente aproveitar ela e pensar já na estratégia de aproveitamento dessa parte nos demais use cases também, então temos nosso trailer file, qual que é o próximo, thumb file, na verdade são 5 tipos de mídias, thumbhub e banner file, pronto, então com isso agora o nosso show de entrada está pronto, exatamente o que a gente precisa, eu acredito que eu coloquei todas as informações que a gente precisa para efetivamente fazer o cadastro de um vídeo, considerando que pode vir ou não essas informações de vídeo, de mídia, que no caso é a mídia, o próprio vídeo do vídeo, ou é o trailer, a thumb file, a thumbhub e o banner file, então feito isso está tudo pronto aqui, pelo menos o nosso show de entrada está ok.

---

← [Proposta de refactor entidades e repositórios](../m23-use-cases-video/f338-m23-a14-proposta-de-refactor-entidades-e-repositorios.md) · [Finalizar o dto de saída de vídeo com null safe](../m23-use-cases-video/f338-m23-a16-finalizar-o-dto-de-saida-de-video-com-null-safe.md) →
