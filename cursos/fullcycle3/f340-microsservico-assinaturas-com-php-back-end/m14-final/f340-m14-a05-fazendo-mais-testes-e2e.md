---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Final"
aula: 5
titulo: "Fazendo mais testes e2e"
duracao: "05:51"
status: transcrita
conteudo_id: 13645
video_id: "36347393-7252-4500-ae66-a2150c51b03a"
temas: []
---

# Fazendo mais testes e2e

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Final](f340-m14-final.md)

← [Teste de e2e na API](../m14-final/f340-m14-a04-teste-de-e2e-na-api.md) · [Testes e2e e criar novo registro na API](../m14-final/f340-m14-a06-testes-e2e-e-criar-novo-registro-na-api.md) →

## Transcrição

**[00:00]** Aqui a gente pode fazer mais testes. Vamos duplicar este. Lembrando que se você ficar duplicando muito, tem uma opção chamada datasets. A gente pode criar datasets para testar diferentes coisas. Normalmente faço isso sem cadastro. Se eu quero uma lista de cadastro, quero cadastrar com caracteres, sem caracteres, com várias opções para validar o que acontece. Então a gente está paginando por default com 15 por página. Se eu crio 20 aqui. Outro ponto sobre os testes que eu já falei, mas é importante deixar bem claro. O teste aqui, a gente está utilizando este refresh database. Cada teste que roda ele faz um refresh database, o que é importante para limpar os testes. Para a gente validar a quantidade é importante, porque senão um vai ter restos do outro, o que vai quebrar nossos testes. Vou criar 20 registros aqui. Então quando eu vou aqui, na primeira página vai ter 15. Aliás, o que eu vou fazer? Eu vou refatorar este teste aqui de cima. Eu vou criar 20 também. Então o total tem que ser 15. Eu vou chamar getPageNatePlans. No segundo, eu vou chamar getPageNatePlansPage2. Eu vou ter 20, só que eu vou recuperar na

**[01:51]** página 2. Então para recuperar na página 2, eu vou passar aqui um parâmetro. Passar um parâmetro no Page2. Justamente o parâmetro que a gente definiu lá. Então aqui o total vai ser 5. E a estrutura é a mesma, o total aqui. Estou validando apenas a estrutura, poderia ficar o total, se está tornando o total certinho, enfim. Então tem infinidade de testes que a gente pode fazer. Será que passou de primeira? Passou de primeira. Maravilha. A gente já testou a página 2. Quem mais a gente pode testar? Então agora eu vou testar o Page. A gente já testou o TotalPerPage. Vamos duplicar este cara aqui. Vamos testar agora o TotalPerPage. O parâmetro que a gente colocou chama PerPage. Eu deixei este parâmetro aqui. PerPage. PerPage eu quero agora 20. Certo? Então eu passo apenas o nosso PerPage.

**[03:13]** Poderia combinar parâmetros também. Você pode testar isso aí. O total tem que ser 20. Estrutura. Não preciso validar a estrutura, já validei antes. Está ok para mim. Vamos dar os testes que vão ver. Perfeito. Eu posso testar aqui. O order eu poderia validar. Vou fazer um item bonito para ver se está ordenado ou não. Você pode validar isso aí. O Page a gente testou, que foi o mais importante. TotalPerPage. E agora vamos testar o filtro. Eu vou criar agora 10 registros, padrões. Só que eu vou criar 10 com um nome.

**[04:01]** E aqui no filter eu vou passar a palavra Custom. Eu vou filtrar algo que contenha a palavra Custom. Então o total que vai retornar para mim é 10. Porque vai ter 10 aqui, mais 10 daqui é 20. Mas eu quero retornar apenas 10 por causa do meu filtro. Nomei aqui. Falhou. Porque retornou 0, eu espero 10. Agora a gente valida por quê? Custom. Vamos lá validar.

**[04:55]** Saber que o nosso plano está filtrando pelo nome. Porque o nome é passando pelo nome igual. Ele não fez um like aqui na descrição. Beleza. Então o que a gente pode fazer? Eu coloco o nome aqui. Apenas Custom. Beleza. Então eu crio com apenas Custom e filtro por Custom. Agora sim. A implementação está certinha. É apenas o critério de pesquisa que a gente definiu. Enfim, então está aqui. Com isso a gente testou a maioria dos recursos do nosso Red Plans. É isso que a gente precisa e bora continuar.

---

← [Teste de e2e na API](../m14-final/f340-m14-a04-teste-de-e2e-na-api.md) · [Testes e2e e criar novo registro na API](../m14-final/f340-m14-a06-testes-e2e-e-criar-novo-registro-na-api.md) →
