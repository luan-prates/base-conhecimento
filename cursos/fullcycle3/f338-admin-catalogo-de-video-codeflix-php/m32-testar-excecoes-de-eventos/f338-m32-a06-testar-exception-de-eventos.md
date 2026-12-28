---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testar exceções de eventos"
aula: 6
titulo: "Testar exception de eventos"
duracao: "03:39"
status: transcrita
conteudo_id: 9147
video_id: "29084c93-8c08-4712-824d-8047aeacc9fc"
temas: []
---

# Testar exception de eventos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testar exceções de eventos](f338-m32-testar-excecoes-de-eventos.md)

← [Testar exception de upload de arquivos parte 2](../m32-testar-excecoes-de-eventos/f338-m32-a05-testar-exception-de-upload-de-arquivos-parte-2.md) · [Mover testes para o base test](../m32-testar-excecoes-de-eventos/f338-m32-a07-mover-testes-para-o-base-test.md) →

## Transcrição

**[00:00]** Agora, o nosso próximo teste é justamente sobre o evento, então vamos testar agora o nosso evento. A gente tem aqui o nosso videoeventstub, porque a gente trabalha com stub aqui para não trabalhar com o evento real, porque se não joga isso para a produção, eu já expliquei isso antes. Então a gente vai trabalhar com o evento desse cara aqui, exatamente como a gente fez lá do arquivos. Então quando eu chamar o nosso despath, eu posso vir aqui, eu posso chutar aqui no construtor para não mexer no despath, e aqui no construtor eu pego um event e passo um disso para pegar a própria classe, então estou disparando ela mesmo com o evento, e a partir do momento que eu faço isso, eu consigo fazer aquele event listener e escutar esse evento daqui e com isso então a gente consegue fazer a nossa exception.

**[00:48]** Beleza. Vamos criar aqui o nosso teste, realmente precisamos de um comentário. Teste. Vou chamar esse cara aqui de, por exemplo, igual a gente fez o de cima aqui, para seguir o mesmo padrão de nomes. Caso agora, event exception. É o que a gente está testando agora. Então, nesse evento aqui, ele está trazendo o mesmo exemplo de cima, vou criar do zero, não vou pegar o falho sumido. Eu pego o event, listen, o que a gente vai escutar? Não vou explicar passo a passo como a gente fez, por exemplo, fazer falhar, depois funcionar, só para a gente entender de novo, mas eu já fiz isso antes.

**[01:34]** Então eu pego o event listener, qual o evento que eu vou escutar? Agora o nosso event stub, que é o que ele é disparado aqui. Vamos executar o nosso event script. Importar essa classe, para evitar o erro que aconteceu na última aula. Faço a função de callbacks. Eu faço um call exception. Beleza. Dentro do call catch. Dentro do try. O que eu vou fazer? Eu vou pegar o nosso SUT. Esse é o make SUT. Nesse SUT eu vou copiar aqui e reassinar tudo aqui de cima, porque ele só vai disparar o evento quando a gente passar um video file.

**[02:19]** Aqui eu vou deixar até diferente, vou deixar um trailer. Se eu for copiar aqui primeiro. Um trailer file. Roda esse teste aqui para ver se não quebrou. Normal. Beleza. Copio aqui o nosso input. E jogo. Jogo aqui direto, fica mais, alinhar menos. Beleza. E passar aqui para baixo. É para falhar, então eu faço um dis. Jogo. Falso. Se tiver qualquer exceção, aqui a gente tem uma verificação banca, então eu faço um dis. Tá certo. Database has. Database count. Tem que ser zero. Perfeito.

**[03:10]** Descobri o nosso teste, bem simples. Não fui tão detalhista explicando aqui porque eu já expliquei isso antes. E vamos ver. Vamos ver se vai acertar de primeira. CTRL ALT R. E funcionou de primeira. CTRL ALT F. Para rodar todos os testes do arquivo. E no meu caso, CTRL ALT L. Então CTRL, mas se você estiver no Mac já sabe que os atalhos são diferentes. 3D vai passar todos. E passou com sucesso. Então é isso aí e bora para a nossa próxima aula.

---

← [Testar exception de upload de arquivos parte 2](../m32-testar-excecoes-de-eventos/f338-m32-a05-testar-exception-de-upload-de-arquivos-parte-2.md) · [Mover testes para o base test](../m32-testar-excecoes-de-eventos/f338-m32-a07-mover-testes-para-o-base-test.md) →
