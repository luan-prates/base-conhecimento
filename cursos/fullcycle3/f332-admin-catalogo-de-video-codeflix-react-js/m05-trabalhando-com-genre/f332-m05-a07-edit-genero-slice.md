---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Trabalhando com Genre"
aula: 7
titulo: "Edit Genero Slice"
duracao: "06:14"
status: transcrita
conteudo_id: 9855
video_id: "25ccc886-9ed2-4a80-b43f-dd7d5c819065"
temas: []
---

# Edit Genero Slice

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Trabalhando com Genre](f332-m05-trabalhando-com-genre.md)

← [Edit Genero Page](../m05-trabalhando-com-genre/f332-m05-a06-edit-genero-page.md) · [Create Genero List](../m05-trabalhando-com-genre/f332-m05-a08-create-genero-list.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Eu espero que vocês estejam muito bem. Eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais um dos nossos aulos. Para você que me conhece, para você que não me conhece, prazer, meu nome é Vitor Alencar, sou engenheiro de software com mais de 10 anos de experiência, atualmente trabalhando e morando aqui em Berlim, na Alemanha. E galera, vamos dar continuidade aqui à criação de gêneros. A gente está na página de edit, a gente está fazendo a parte de edição. Na última aula a gente parou ali na chamada dos hooks e o objetivo é que a gente continue agora para tratar o formulário e fazer sim a edição dos nossos gêneros, beleza? Então, sem mais delongas, vem aqui comigo, vamos dar continuidade. E olha só, a gente parou aqui na última aula onde a gente importou todos os hooks, mas a gente não tratou eles de fato e é isso que a gente vai estar fazendo agora. Aqui dentro, agora que a gente tem todos os hooks, eu vou ter a minha função de handleChange e dentro dela a gente vai fazer igual como a gente já estava fazendo basicamente em todos os outros componentes, onde a gente tem o nosso event e o target, a gente está acertando o valor baseado no event e no target.

**[01:07]** Não só isso, agora a gente também tem a nossa função assíncrona de handleSubmit e aqui igual como a gente estava fazendo, eu vou cancelar aqui o comportamento padrão do formulário do event.preventDefault e aqui eu vou ter o meu updateGender e aí eu passo meu id e eu faço aquele mesmo mapping que a gente viu na aula passada. Nas aulas passadas a gente já estava fazendo a parte do create. Não só isso, agora a gente precisa de dois user effects. O primeiro user effect a gente vai tratar aqui do nosso status para saber quando o meu gênero está atualizado ou não. Eu vou ter aqui o status de erro e o meu status de sucesso, beleza? Vou importar aqui o meu user effect.

**[01:55]** Não só isso, eu preciso setar o valor. Então agora eu vou ter um outro user effect para que quando eu tenha um gênero, ou seja, quando eu retornar ali da minha API, eu vou setar esse gênero.data porque a nossa API tem data.data E aqui dentro a gente vai passar o gênero. Beleza! O que está faltando agora é a gente de fato popular o nosso querido formulário. Vou vir aqui, vou descomentar e tudo já está mais ou menos no lugar. A única coisa que está faltando aqui é que ele está dizendo que o meu disabled está minúsculo e precisa ser maiúsculo e agora está tudo certo. Eu posso vir aqui e fazer até uma coisa que eu gosto de fazer que é simplesmente dar um sort aqui para ver se fica em ordem crescente. E agora eu vou salvar. O nosso formulário ele já deve estar genérico o suficiente para compreender quando a gente receber os elementos, tá bom? E é isso que a gente vai testar agora. Então vou recarregar minha página aqui no meu edit. Deixa eu vir aqui e salvar esse elemento aqui. Aqui no meu path eu vou vir agora e importar o componente que a gente criou. Então aqui a gente já vai ter o nosso edit.

**[03:20]** Show de bola! E agora eu vou passar aqui para ele. Olha só, ele já está pegando um ID mas eu vou voltar aqui. Vou olhar aqui na API um dos IDs que estão sendo utilizados. Aqui a gente tem esse Norway. Vou vir aqui e vou testar um ID para saber se esse ID está válido. Então olha só a gente tem aqui um ID válido. Eu vou vir aqui no meu general, edit e eu vou colar esse ID pra gente tentar buscar. Olha só que coisa maravilhosa! O nosso edit já está funcionando corretamente. Então posso vir aqui agora, como a gente já fez ele de forma genérica, eu vou deletar algumas dessas categorias, vou adicionar mais uma outra, vou salvar e minha categoria foi atualizada com sucesso. E caso esteja faltando alguma coisa, por exemplo, se não existe categorias ele vai dar o erro. A API já está tratando isso, não pode nenhuma categoria vazia. Então olha só, a gente já pode retornar aqui e agora a gente pode cuidar inclusive do que está faltando que é a nossa página de listagem. Então já o create está funcionando. Vamos voltar aqui, vir aqui create e eu posso criar uma categoria. Não é categoria, é gênero. Posso criar um novo gênero, ação. E eu posso dizer que as categorias vão ser essas categorias geradas.

**[04:56]** Vou salvar e vou pegar aqui, por exemplo, vou salvar mais uma vez pra gente pegar o ID que está sendo utilizado aqui. Olha só, então no fetch ele está me retornando um ID e esse ID a gente vai utilizar aqui pra fazer o edit desse gênero. Então a gente tem aqui o nosso gênero de ação com as nossas categorias já sendo trabalhadas da melhor forma possível. Tudo funcionando, tudo bonitinho. Vamos dar continuidade aqui agora dentro da nossa aplicação. Então, finalizado o create, finalizado o edit, agora a gente parte para a listagem e para a delação. Então é isso galera, espero que você tenha curtido essa aula curtinha.

**[05:48]** Se ficou algum dúvida, não deixe de me mandar. Me manda lá em todas as redes sociais, me adiciona em todas elas. Meu nome lá é Vitor N. Alencar. Vou ficar mega, mega, mega feliz de responder todos vocês. Me diz o que você está achando das aulas, se está agregando conteúdo no seu dia a dia, se está sendo produtivo. A gente já está vendo várias coisas juntos. E eu vou ficando por aqui. Eu vejo você na próxima. Até mais. Legendas pela comunidade Amara.org

---

← [Edit Genero Page](../m05-trabalhando-com-genre/f332-m05-a06-edit-genero-page.md) · [Create Genero List](../m05-trabalhando-com-genre/f332-m05-a08-create-genero-list.md) →
