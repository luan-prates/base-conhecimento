---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validação do Domínio"
aula: 6
titulo: "Customizando a quantidade de mínima de caracteres"
duracao: "04:05"
status: transcrita
conteudo_id: 12774
video_id: "5983d1de-017e-4533-8de0-b2ceb37ddf88"
temas: []
---

# Customizando a quantidade de mínima de caracteres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validação do Domínio](f340-m05-validacao-do-dominio.md)

← [Customizando a quantidade de caracteres de excessão do domain validator](../m05-validacao-do-dominio/f340-m05-a05-customizando-a-quantidade-de-caracteres-de.md) · [Validar string nula ou quantidade máxima](../m05-validacao-do-dominio/f340-m05-a07-validar-string-nula-ou-quantidade-maxima.md) →

## Transcrição

**[00:00]** Continuando aqui, agora nós vamos olhar a quantidade mínima de caracteres. Pra isso, eu vou copiar esses três testes aqui, como a gente já fez bastante, então eu vou copiar esses três, duplico eles, comand shift seta pra baixo, ou ctrl shift seta pra baixo. Agora eu vou lá e tenho CSTRING and MINCHARACTERES, então eu vou definir aqui um VALUE, vou dizer agora um STR MIN, vou dar um ctrl D aqui, um comand D, STR, STRING, MIN, LENGTH, perfeito. Aqui a quantidade mínima de caracteres, eu vou deixá-la como, por exemplo, como 2, então eu vou passar apenas um caractere aqui, vou deixar com 3, vai ficar melhor.

**[00:48]** 3 caracteres, aqui eu vou passar apenas um A, nosso VALUE A, e a mensagem aqui, ela precisa ser diferente, então no caso aqui, vou passar uma mensagem, vou pensar que a mensagem, the value must be at, list, o valor default vou deixar de 3 caracteres, beleza. No segundo caso aqui, a gente já vai personalizar a quantidade mínima, então eu vou deixar a quantidade mínima de caracteres sendo 10, cuidado com o nome dos testes aqui, se tiver o mesmo teste com o mesmo nome, vai dar erro, e eu colo isso, só que aqui agora a quantidade mínima de caracteres a gente definiu como 3.

**[01:53]** No terceiro caso aqui, eu quero que fale, a quantidade mínima vai ser 4, eu estou passando aqui um total de 3 caracteres, e aqui eu só mudo a mensagem, perfeito, os testes estão feitos, porque é bem semelhante àquilo que a gente já fez, beleza, agora vamos a nossa implementação, a implementação basicamente, CTRL C, CTRL V, aqui a gente muda de MAX para MIN, e vamos trabalhar ele, então nosso VALUE pode ser NULL, beleza, pode ser vazio, quantidade mínima de caracteres default, vou deixar como 3, deixa eu ver se deixei meu teste, beleza, e posso passar uma mensagem personalizada, então a mensagem que a gente vai ter aqui, vai ser essa, e a gente customiza apenas o VALUE, no caso o LENGTH, e aqui a gente pega o nosso LENGTH, perfeito, se for menor, se a quantidade de caracteres for menor do que o LENGTH definido, ele vai dar um EXCEPTION, então teoricamente todos esses testes aqui devem passar, se não passar a gente vai trabalhar em cima deles, será que passou de primeira?

**[03:26]** Olha só, passou de primeira, e agora o que você pode fazer de lição de caso, pode vir aqui e mudar esses valores e ver esses testes falhando, mas como a gente já fez esse teste antes, na opção de MAX, onde a gente validou a quantidade máxima de caracteres, então dificilmente aqui vai ter um erro, a gente conseguiu validar os 3 casos, onde a quantidade de caracteres tem que ser pelo menos 3, onde a gente define um LENGTH, a gente pode personalizar isso, um MIN LENGTH, e no outro caso aqui, onde a gente personalizou tanto o MIN LENGTH e também a gente passou a nossa mensagem customizada, então tudo isso foi feito e validado, então é isso aí e bora continuar.

---

← [Customizando a quantidade de caracteres de excessão do domain validator](../m05-validacao-do-dominio/f340-m05-a05-customizando-a-quantidade-de-caracteres-de.md) · [Validar string nula ou quantidade máxima](../m05-validacao-do-dominio/f340-m05-a07-validar-string-nula-ou-quantidade-maxima.md) →
